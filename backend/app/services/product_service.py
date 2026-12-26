"""Business logic for Product CRUD operations.

Keeping database queries and validation checks here keeps route handlers
clean, short, and easy to read.
"""

from typing import List, Optional

from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.category import Category
from app.models.product import Product
from app.models.supplier import Supplier
from app.schemas.product import ProductCreate, ProductUpdate


def _ensure_category_exists(db: Session, category_id: int) -> None:
    """Verify that the referenced category exists in PostgreSQL."""
    category = db.query(Category).filter(Category.id == category_id).first()
    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Category with id {category_id} not found.",
        )


def _ensure_supplier_exists(db: Session, supplier_id: Optional[int]) -> None:
    """Verify that the referenced supplier exists (when provided)."""
    if supplier_id is None:
        return
    supplier = db.query(Supplier).filter(Supplier.id == supplier_id).first()
    if supplier is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Supplier with id {supplier_id} not found.",
        )


def _ensure_sku_is_unique(
    db: Session,
    sku: str,
    exclude_product_id: Optional[int] = None,
) -> None:
    """Prevent duplicate SKU values across products."""
    query = db.query(Product).filter(Product.sku == sku)
    if exclude_product_id is not None:
        query = query.filter(Product.id != exclude_product_id)

    if query.first() is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"A product with SKU '{sku}' already exists.",
        )


def list_products(db: Session) -> List[Product]:
    """Return all products ordered by newest/ID ascending."""
    return db.query(Product).order_by(Product.id.asc()).all()


def get_product_by_id(db: Session, product_id: int) -> Product:
    """Fetch a single product by ID or raise 404 Not Found."""
    product = db.query(Product).filter(Product.id == product_id).first()
    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with id {product_id} not found.",
        )
    return product


def create_product(db: Session, payload: ProductCreate) -> Product:
    """Validate references & SKU, then insert a new product row."""
    clean_sku = payload.sku.strip()
    clean_name = payload.name.strip()

    _ensure_category_exists(db, payload.category_id)
    _ensure_supplier_exists(db, payload.supplier_id)
    _ensure_sku_is_unique(db, clean_sku)

    product = Product(
        name=clean_name,
        description=payload.description,
        category_id=payload.category_id,
        supplier_id=payload.supplier_id,
        sku=clean_sku,
        unit_price=payload.unit_price,
        cost_price=payload.cost_price,
        quantity=payload.quantity,
        reorder_level=payload.reorder_level,
    )

    try:
        db.add(product)
        db.commit()
        db.refresh(product)
        return product
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Product violates a database uniqueness or reference constraint.",
        )


def update_product(db: Session, product_id: int, payload: ProductUpdate) -> Product:
    """Validate changes and update an existing product row."""
    product = get_product_by_id(db, product_id)

    clean_sku = payload.sku.strip()
    clean_name = payload.name.strip()

    _ensure_category_exists(db, payload.category_id)
    _ensure_supplier_exists(db, payload.supplier_id)
    _ensure_sku_is_unique(db, clean_sku, exclude_product_id=product_id)

    product.name = clean_name
    product.description = payload.description
    product.category_id = payload.category_id
    product.supplier_id = payload.supplier_id
    product.sku = clean_sku
    product.unit_price = payload.unit_price
    product.cost_price = payload.cost_price
    product.quantity = payload.quantity
    product.reorder_level = payload.reorder_level

    try:
        db.commit()
        db.refresh(product)
        return product
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Updated product violates a database uniqueness or reference constraint.",
        )


def delete_product(db: Session, product_id: int) -> Product:
    """Delete an existing product by ID."""
    product = get_product_by_id(db, product_id)
    db.delete(product)
    db.commit()
    return product
