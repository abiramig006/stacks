"""API routes for Inventory Management operations."""

from typing import List, Optional

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.inventory_transaction import TransactionType
from app.schemas.inventory import (
    InventoryAdjustmentResponse,
    InventoryStockRequest,
    InventoryTransactionResponse,
)
from app.schemas.product import ProductResponse
from app.services import inventory_service

router = APIRouter(prefix="/api/inventory", tags=["Inventory"])


@router.post(
    "/stock-in",
    response_model=InventoryAdjustmentResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Stock In",
    description="Add stock to a product and record a STOCK_IN transaction atomically.",
)
def stock_in(
    payload: InventoryStockRequest,
    db: Session = Depends(get_db),
) -> InventoryAdjustmentResponse:
    return inventory_service.stock_in(db, payload)


@router.post(
    "/stock-out",
    response_model=InventoryAdjustmentResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Stock Out",
    description=(
        "Remove stock from a product and record a STOCK_OUT transaction atomically. "
        "Fails with 400 if available stock is insufficient."
    ),
)
def stock_out(
    payload: InventoryStockRequest,
    db: Session = Depends(get_db),
) -> InventoryAdjustmentResponse:
    return inventory_service.stock_out(db, payload)


@router.get(
    "/transactions",
    response_model=List[InventoryTransactionResponse],
    summary="Transaction History",
    description="Return inventory transaction history (optionally filtered by product or type).",
)
def list_transactions(
    product_id: Optional[int] = Query(default=None, gt=0),
    transaction_type: Optional[TransactionType] = Query(default=None),
    db: Session = Depends(get_db),
) -> List[InventoryTransactionResponse]:
    return inventory_service.list_transactions(
        db,
        product_id=product_id,
        transaction_type=transaction_type,
    )


@router.get(
    "/low-stock",
    response_model=List[ProductResponse],
    summary="Low Stock Products",
    description="Return all products where current quantity <= reorder_level.",
)
def list_low_stock_products(
    db: Session = Depends(get_db),
) -> List[ProductResponse]:
    return inventory_service.list_low_stock_products(db)
