"""Business logic for Inventory Management (stock-in, stock-out, history, alerts).

Both stock-in and stock-out run inside a single database transaction with
row-level locking (`with_for_update()`) so product quantities and transaction
records always stay consistent and never go negative under concurrent requests.
"""

from typing import List, Optional

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.inventory_transaction import InventoryTransaction, TransactionType
from app.models.product import Product
from app.schemas.inventory import (
    InventoryAdjustmentResponse,
    InventoryStockRequest,
)


def _apply_stock_change(
    db: Session,
    payload: InventoryStockRequest,
    transaction_type: TransactionType,
) -> InventoryAdjustmentResponse:
    """Atomically update product quantity and record the inventory transaction."""
    try:
        # Lock the product row until commit/rollback so concurrent updates cannot race
        product = (
            db.query(Product)
            .filter(Product.id == payload.product_id)
            .with_for_update()
            .first()
        )
        if product is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Product with id {payload.product_id} not found.",
            )

        previous_quantity = product.quantity

        if transaction_type == TransactionType.STOCK_IN:
            new_quantity = previous_quantity + payload.quantity
        else:
            if previous_quantity < payload.quantity:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=(
                        f"Insufficient stock for '{product.name}'. "
                        f"Available: {previous_quantity}, requested: {payload.quantity}."
                    ),
                )
            new_quantity = previous_quantity - payload.quantity

        # Update product stock count and record audit transaction together
        product.quantity = new_quantity
        transaction = InventoryTransaction(
            product_id=product.id,
            transaction_type=transaction_type.value,
            quantity=payload.quantity,
            reference=payload.reference.strip() if payload.reference else None,
            notes=payload.notes,
        )
        db.add(transaction)
        db.commit()
        db.refresh(product)
        db.refresh(transaction)

        action_word = "added to" if transaction_type == TransactionType.STOCK_IN else "removed from"
        return InventoryAdjustmentResponse(
            message=f"{payload.quantity} unit(s) {action_word} '{product.name}'.",
            product_id=product.id,
            product_name=product.name,
            previous_quantity=previous_quantity,
            new_quantity=new_quantity,
            transaction=transaction,
        )
    except HTTPException:
        db.rollback()
        raise
    except Exception:
        db.rollback()
        raise


def stock_in(db: Session, payload: InventoryStockRequest) -> InventoryAdjustmentResponse:
    """Increase product stock and record a STOCK_IN transaction."""
    return _apply_stock_change(db, payload, TransactionType.STOCK_IN)


def stock_out(db: Session, payload: InventoryStockRequest) -> InventoryAdjustmentResponse:
    """Decrease product stock (if sufficient) and record a STOCK_OUT transaction."""
    return _apply_stock_change(db, payload, TransactionType.STOCK_OUT)


def list_transactions(
    db: Session,
    product_id: Optional[int] = None,
    transaction_type: Optional[TransactionType] = None,
) -> List[InventoryTransaction]:
    """Return inventory transaction history ordered newest first."""
    query = db.query(InventoryTransaction)

    if product_id is not None:
        query = query.filter(InventoryTransaction.product_id == product_id)
    if transaction_type is not None:
        query = query.filter(InventoryTransaction.transaction_type == transaction_type.value)

    return query.order_by(
        InventoryTransaction.created_at.desc(),
        InventoryTransaction.id.desc(),
    ).all()


def list_low_stock_products(db: Session) -> List[Product]:
    """Return all products whose current quantity is <= reorder_level."""
    return (
        db.query(Product)
        .filter(Product.quantity <= Product.reorder_level)
        .order_by(Product.quantity.asc(), Product.id.asc())
        .all()
    )
