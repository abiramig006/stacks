"""Business logic for Sales Management.

Key guarantees during `create_sale`:
1. Single atomic database transaction: if ANY item fails validation or lacks
   stock, the entire sale, all sale items, all stock reductions, and all
   inventory transactions are rolled back together.
2. Row-level locking (`with_for_update()`) in sorted `product_id` order prevents
   deadlocks and race conditions under concurrent checkouts.
3. Each sale item reduces `Product.quantity` and records a `STOCK_OUT`
   `InventoryTransaction` **exactly once**.
"""

from collections import defaultdict
from decimal import Decimal
from typing import Dict, List

from fastapi import HTTPException, status
from sqlalchemy.orm import Session, joinedload

from app.models.inventory_transaction import InventoryTransaction, TransactionType
from app.models.product import Product
from app.models.sale import Sale
from app.models.sale_item import SaleItem
from app.schemas.sale import SaleCreate, SaleItemResponse, SaleResponse


def _serialize_sale(sale: Sale) -> SaleResponse:
    """Convert a Sale ORM object (with loaded items & products) into SaleResponse."""
    return SaleResponse(
        id=sale.id,
        customer_name=sale.customer_name,
        payment_method=sale.payment_method,
        notes=sale.notes,
        total_amount=sale.total_amount,
        created_at=sale.created_at,
        items=[
            SaleItemResponse(
                id=item.id,
                product_id=item.product_id,
                product_name=item.product.name if item.product else None,
                quantity=item.quantity,
                unit_price=item.unit_price,
                subtotal=item.subtotal,
            )
            for item in sale.items
        ],
    )


def create_sale(db: Session, payload: SaleCreate) -> SaleResponse:
    """Create a multi-item sale atomically and reduce stock once per item."""
    if not payload.items:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="A sale must contain at least one item.",
        )

    # Aggregate requested quantities per product_id so duplicate entries for the
    # same product in one sale cannot bypass the stock availability check.
    requested_totals: Dict[int, int] = defaultdict(int)
    for item in payload.items:
        requested_totals[item.product_id] += item.quantity

    sorted_product_ids = sorted(requested_totals.keys())

    try:
        # Lock all involved product rows in deterministic ID order to avoid deadlocks
        locked_products = (
            db.query(Product)
            .filter(Product.id.in_(sorted_product_ids))
            .order_by(Product.id.asc())
            .with_for_update()
            .all()
        )
        products_by_id: Dict[int, Product] = {p.id: p for p in locked_products}

        # 1. Verify every product exists
        for product_id in sorted_product_ids:
            if product_id not in products_by_id:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=f"Product with id {product_id} not found.",
                )

        # 2. Verify sufficient stock for every product before mutating anything
        for product_id in sorted_product_ids:
            product = products_by_id[product_id]
            needed = requested_totals[product_id]
            if product.quantity < needed:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=(
                        f"Insufficient stock for '{product.name}'. "
                        f"Available: {product.quantity}, requested: {needed}."
                    ),
                )

        # 3. Create Sale header and flush to get its auto-generated sale.id
        sale = Sale(
            customer_name=payload.customer_name.strip() if payload.customer_name else None,
            payment_method=payload.payment_method.strip() if payload.payment_method else None,
            notes=payload.notes,
            total_amount=Decimal("0.00"),
        )
        db.add(sale)
        db.flush()

        # 4. Create SaleItem rows, deduct stock once per item, and log STOCK_OUT
        total_amount = Decimal("0.00")
        for item_req in payload.items:
            product = products_by_id[item_req.product_id]
            unit_price = product.unit_price
            subtotal = unit_price * item_req.quantity
            total_amount += subtotal

            # Reduce stock exactly once for this sale item
            product.quantity -= item_req.quantity

            sale_item = SaleItem(
                sale_id=sale.id,
                product_id=product.id,
                quantity=item_req.quantity,
                unit_price=unit_price,
                subtotal=subtotal,
            )
            db.add(sale_item)

            # Record exactly one STOCK_OUT inventory transaction for this sale item
            txn = InventoryTransaction(
                product_id=product.id,
                transaction_type=TransactionType.STOCK_OUT.value,
                quantity=item_req.quantity,
                reference=f"SALE-{sale.id}",
                notes=f"Sold {item_req.quantity} unit(s) in Sale #{sale.id}.",
            )
            db.add(txn)

        sale.total_amount = total_amount
        db.commit()

        # Reload with items & product names for the response
        saved_sale = (
            db.query(Sale)
            .options(joinedload(Sale.items).joinedload(SaleItem.product))
            .filter(Sale.id == sale.id)
            .first()
        )
        return _serialize_sale(saved_sale)
    except HTTPException:
        db.rollback()
        raise
    except Exception:
        db.rollback()
        raise


def list_sales(db: Session) -> List[SaleResponse]:
    """Return all sales (newest first) including line items."""
    sales = (
        db.query(Sale)
        .options(joinedload(Sale.items).joinedload(SaleItem.product))
        .order_by(Sale.created_at.desc(), Sale.id.desc())
        .all()
    )
    return [_serialize_sale(sale) for sale in sales]


def get_sale_by_id(db: Session, sale_id: int) -> SaleResponse:
    """Return a single sale by ID (with line items) or raise 404."""
    sale = (
        db.query(Sale)
        .options(joinedload(Sale.items).joinedload(SaleItem.product))
        .filter(Sale.id == sale_id)
        .first()
    )
    if sale is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Sale with id {sale_id} not found.",
        )
    return _serialize_sale(sale)
