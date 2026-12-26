"""API routes for Category CRUD operations."""

from typing import List

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.category import (
    CategoryCreate,
    CategoryDeleteResponse,
    CategoryResponse,
    CategoryUpdate,
)
from app.services import category_service

router = APIRouter(prefix="/api/categories", tags=["Categories"])


@router.post(
    "",
    response_model=CategoryResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create Category",
    description="Add a new grocery product category.",
)
def create_category(
    payload: CategoryCreate,
    db: Session = Depends(get_db),
) -> CategoryResponse:
    return category_service.create_category(db, payload)


@router.get(
    "",
    response_model=List[CategoryResponse],
    summary="List Categories",
    description="Return all product categories.",
)
def list_categories(db: Session = Depends(get_db)) -> List[CategoryResponse]:
    return category_service.list_categories(db)


@router.get(
    "/{category_id}",
    response_model=CategoryResponse,
    summary="Get Category",
    description="Return a single category by ID.",
)
def get_category(
    category_id: int,
    db: Session = Depends(get_db),
) -> CategoryResponse:
    return category_service.get_category_by_id(db, category_id)


@router.put(
    "/{category_id}",
    response_model=CategoryResponse,
    summary="Update Category",
    description="Update an existing category by ID.",
)
def update_category(
    category_id: int,
    payload: CategoryUpdate,
    db: Session = Depends(get_db),
) -> CategoryResponse:
    return category_service.update_category(db, category_id, payload)


@router.delete(
    "/{category_id}",
    response_model=CategoryDeleteResponse,
    summary="Delete Category",
    description="Delete a category if no products reference it.",
)
def delete_category(
    category_id: int,
    db: Session = Depends(get_db),
) -> CategoryDeleteResponse:
    category_service.delete_category(db, category_id)
    return CategoryDeleteResponse(
        message=f"Category with id {category_id} deleted successfully.",
        id=category_id,
    )
