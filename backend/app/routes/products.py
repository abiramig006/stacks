"""API routes for Product CRUD operations."""

from typing import List

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.product import (
    ProductCreate,
    ProductDeleteResponse,
    ProductResponse,
    ProductUpdate,
)
from app.services import product_service

router = APIRouter(prefix="/api/products", tags=["Products"])


@router.post(
    "",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create Product",
    description="Add a new grocery product after validating category, supplier, and SKU.",
)
def create_product(
    payload: ProductCreate,
    db: Session = Depends(get_db),
) -> ProductResponse:
    """Create a new product in PostgreSQL."""
    return product_service.create_product(db, payload)


@router.get(
    "",
    response_model=List[ProductResponse],
    summary="List Products",
    description="Return all grocery products stored in PostgreSQL.",
)
def list_products(db: Session = Depends(get_db)) -> List[ProductResponse]:
    """Return all products."""
    return product_service.list_products(db)


@router.get(
    "/{product_id}",
    response_model=ProductResponse,
    summary="Get Product",
    description="Return a single grocery product by its ID.",
)
def get_product(
    product_id: int,
    db: Session = Depends(get_db),
) -> ProductResponse:
    """Return a single product by ID."""
    return product_service.get_product_by_id(db, product_id)


@router.put(
    "/{product_id}",
    response_model=ProductResponse,
    summary="Update Product",
    description="Update an existing grocery product by its ID.",
)
def update_product(
    product_id: int,
    payload: ProductUpdate,
    db: Session = Depends(get_db),
) -> ProductResponse:
    """Update an existing product."""
    return product_service.update_product(db, product_id, payload)


@router.delete(
    "/{product_id}",
    response_model=ProductDeleteResponse,
    summary="Delete Product",
    description="Delete an existing grocery product by its ID.",
)
def delete_product(
    product_id: int,
    db: Session = Depends(get_db),
) -> ProductDeleteResponse:
    """Delete a product by ID."""
    product_service.delete_product(db, product_id)
    return ProductDeleteResponse(
        message=f"Product with id {product_id} deleted successfully.",
        id=product_id,
    )
