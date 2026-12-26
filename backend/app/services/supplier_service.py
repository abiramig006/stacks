"""Business logic for Supplier CRUD operations."""

from typing import List, Optional

from fastapi import HTTPException, status
from sqlalchemy import func
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.product import Product
from app.models.supplier import Supplier
from app.schemas.supplier import SupplierCreate, SupplierUpdate


def _ensure_supplier_name_unique(
    db: Session,
    name: str,
    exclude_supplier_id: Optional[int] = None,
) -> None:
    """Prevent duplicate supplier names (case-insensitive check)."""
    query = db.query(Supplier).filter(func.lower(Supplier.name) == name.lower())
    if exclude_supplier_id is not None:
        query = query.filter(Supplier.id != exclude_supplier_id)

    if query.first() is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Supplier '{name}' already exists.",
        )


def list_suppliers(db: Session) -> List[Supplier]:
    """Return all suppliers ordered by ID."""
    return db.query(Supplier).order_by(Supplier.id.asc()).all()


def get_supplier_by_id(db: Session, supplier_id: int) -> Supplier:
    """Fetch a single supplier by ID or raise 404 Not Found."""
    supplier = db.query(Supplier).filter(Supplier.id == supplier_id).first()
    if supplier is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Supplier with id {supplier_id} not found.",
        )
    return supplier


def create_supplier(db: Session, payload: SupplierCreate) -> Supplier:
    """Validate uniqueness and create a new supplier."""
    clean_name = payload.name.strip()
    if not clean_name:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Supplier name cannot be blank.",
        )

    _ensure_supplier_name_unique(db, clean_name)

    supplier = Supplier(
        name=clean_name,
        contact_person=payload.contact_person,
        phone=payload.phone,
        email=payload.email,
        address=payload.address,
    )
    try:
        db.add(supplier)
        db.commit()
        db.refresh(supplier)
        return supplier
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Supplier '{clean_name}' already exists.",
        )


def update_supplier(db: Session, supplier_id: int, payload: SupplierUpdate) -> Supplier:
    """Validate changes and update an existing supplier."""
    supplier = get_supplier_by_id(db, supplier_id)

    clean_name = payload.name.strip()
    if not clean_name:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Supplier name cannot be blank.",
        )

    _ensure_supplier_name_unique(db, clean_name, exclude_supplier_id=supplier_id)

    supplier.name = clean_name
    supplier.contact_person = payload.contact_person
    supplier.phone = payload.phone
    supplier.email = payload.email
    supplier.address = payload.address
    try:
        db.commit()
        db.refresh(supplier)
        return supplier
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Supplier '{clean_name}' already exists.",
        )


def delete_supplier(db: Session, supplier_id: int) -> Supplier:
    """Delete a supplier only if no products still reference it."""
    supplier = get_supplier_by_id(db, supplier_id)

    product_count = (
        db.query(Product).filter(Product.supplier_id == supplier_id).count()
    )
    if product_count > 0:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=(
                f"Cannot delete supplier with id {supplier_id} because "
                f"{product_count} product(s) still reference it."
            ),
        )

    db.delete(supplier)
    db.commit()
    return supplier
