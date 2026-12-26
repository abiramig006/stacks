"""API routes for Supplier CRUD operations."""

from typing import List

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.supplier import (
    SupplierCreate,
    SupplierDeleteResponse,
    SupplierResponse,
    SupplierUpdate,
)
from app.services import supplier_service

router = APIRouter(prefix="/api/suppliers", tags=["Suppliers"])


@router.post(
    "",
    response_model=SupplierResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create Supplier",
    description="Add a new grocery supplier.",
)
def create_supplier(
    payload: SupplierCreate,
    db: Session = Depends(get_db),
) -> SupplierResponse:
    return supplier_service.create_supplier(db, payload)


@router.get(
    "",
    response_model=List[SupplierResponse],
    summary="List Suppliers",
    description="Return all suppliers.",
)
def list_suppliers(db: Session = Depends(get_db)) -> List[SupplierResponse]:
    return supplier_service.list_suppliers(db)


@router.get(
    "/{supplier_id}",
    response_model=SupplierResponse,
    summary="Get Supplier",
    description="Return a single supplier by ID.",
)
def get_supplier(
    supplier_id: int,
    db: Session = Depends(get_db),
) -> SupplierResponse:
    return supplier_service.get_supplier_by_id(db, supplier_id)


@router.put(
    "/{supplier_id}",
    response_model=SupplierResponse,
    summary="Update Supplier",
    description="Update an existing supplier by ID.",
)
def update_supplier(
    supplier_id: int,
    payload: SupplierUpdate,
    db: Session = Depends(get_db),
) -> SupplierResponse:
    return supplier_service.update_supplier(db, supplier_id, payload)


@router.delete(
    "/{supplier_id}",
    response_model=SupplierDeleteResponse,
    summary="Delete Supplier",
    description="Delete a supplier if no products reference it.",
)
def delete_supplier(
    supplier_id: int,
    db: Session = Depends(get_db),
) -> SupplierDeleteResponse:
    supplier_service.delete_supplier(db, supplier_id)
    return SupplierDeleteResponse(
        message=f"Supplier with id {supplier_id} deleted successfully.",
        id=supplier_id,
    )
