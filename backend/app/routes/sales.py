"""API routes for Sales Management."""

from typing import List

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.sale import SaleCreate, SaleResponse
from app.services import sales_service

router = APIRouter(prefix="/api/sales", tags=["Sales"])


@router.post(
    "",
    response_model=SaleResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create Sale",
    description=(
        "Create a multi-product sale atomically. Calculates totals from current "
        "product prices, reduces stock once per item, and records one STOCK_OUT "
        "inventory transaction per item."
    ),
)
def create_sale(
    payload: SaleCreate,
    db: Session = Depends(get_db),
) -> SaleResponse:
    return sales_service.create_sale(db, payload)


@router.get(
    "",
    response_model=List[SaleResponse],
    summary="List Sales",
    description="Return all sales with their line items (newest first).",
)
def list_sales(db: Session = Depends(get_db)) -> List[SaleResponse]:
    return sales_service.list_sales(db)


@router.get(
    "/{sale_id}",
    response_model=SaleResponse,
    summary="Get Sale",
    description="Return a single sale by ID with its line items.",
)
def get_sale(
    sale_id: int,
    db: Session = Depends(get_db),
) -> SaleResponse:
    return sales_service.get_sale_by_id(db, sale_id)
