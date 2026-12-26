"""Pydantic schemas for Inventory Management endpoints."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field

from app.models.inventory_transaction import TransactionType


class InventoryStockRequest(BaseModel):
    """Request body for stock-in and stock-out endpoints."""

    product_id: int = Field(..., gt=0, examples=[1])
    quantity: int = Field(
        ...,
        gt=0,
        examples=[15],
        description="Number of units to add or remove (must be > 0).",
    )
    reference: Optional[str] = Field(
        default=None,
        max_length=100,
        examples=["PO-2026-001"],
        description="Optional reference ID such as a purchase order or invoice number.",
    )
    notes: Optional[str] = Field(
        default=None,
        examples=["Morning delivery from supplier."],
    )


class InventoryTransactionResponse(BaseModel):
    """Response schema for a single inventory transaction record."""

    id: int
    product_id: int
    transaction_type: TransactionType
    quantity: int
    reference: Optional[str] = None
    notes: Optional[str] = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class InventoryAdjustmentResponse(BaseModel):
    """Response returned after a successful stock-in or stock-out operation."""

    message: str
    product_id: int
    product_name: str
    previous_quantity: int
    new_quantity: int
    transaction: InventoryTransactionResponse
