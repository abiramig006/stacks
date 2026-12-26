"""Business logic for Category CRUD operations."""

from typing import List, Optional

from fastapi import HTTPException, status
from sqlalchemy import func
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.category import Category
from app.models.product import Product
from app.schemas.category import CategoryCreate, CategoryUpdate


def _ensure_category_name_unique(
    db: Session,
    name: str,
    exclude_category_id: Optional[int] = None,
) -> None:
    """Prevent duplicate category names (case-insensitive check)."""
    query = db.query(Category).filter(func.lower(Category.name) == name.lower())
    if exclude_category_id is not None:
        query = query.filter(Category.id != exclude_category_id)

    if query.first() is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Category '{name}' already exists.",
        )


def list_categories(db: Session) -> List[Category]:
    """Return all categories ordered by ID."""
    return db.query(Category).order_by(Category.id.asc()).all()


def get_category_by_id(db: Session, category_id: int) -> Category:
    """Fetch a single category by ID or raise 404 Not Found."""
    category = db.query(Category).filter(Category.id == category_id).first()
    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Category with id {category_id} not found.",
        )
    return category


def create_category(db: Session, payload: CategoryCreate) -> Category:
    """Validate uniqueness and create a new category."""
    clean_name = payload.name.strip()
    if not clean_name:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Category name cannot be blank.",
        )

    _ensure_category_name_unique(db, clean_name)

    category = Category(name=clean_name, description=payload.description)
    try:
        db.add(category)
        db.commit()
        db.refresh(category)
        return category
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Category '{clean_name}' already exists.",
        )


def update_category(db: Session, category_id: int, payload: CategoryUpdate) -> Category:
    """Validate changes and update an existing category."""
    category = get_category_by_id(db, category_id)

    clean_name = payload.name.strip()
    if not clean_name:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Category name cannot be blank.",
        )

    _ensure_category_name_unique(db, clean_name, exclude_category_id=category_id)

    category.name = clean_name
    category.description = payload.description
    try:
        db.commit()
        db.refresh(category)
        return category
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Category '{clean_name}' already exists.",
        )


def delete_category(db: Session, category_id: int) -> Category:
    """Delete a category only if no products still reference it."""
    category = get_category_by_id(db, category_id)

    product_count = (
        db.query(Product).filter(Product.category_id == category_id).count()
    )
    if product_count > 0:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=(
                f"Cannot delete category with id {category_id} because "
                f"{product_count} product(s) still reference it."
            ),
        )

    db.delete(category)
    db.commit()
    return category
