"""Pydantic schemas for Sales Management endpoints."""

from datetime import datetime
from decimal import Decimal
from typing import List, Optional

from pydantic import BaseModel, ConfigDict, Field


class SaleItemCreate(BaseModel):
    """Single product line item requested inside POST /api/sales."""

    product_id: int = Field(..., gt=0, examples=[1])
    quantity: int = Field(
        ...,
        gt=0,
        examples=[2],
        description="Units sold (must be > 0).",
    )


class SaleCreate(BaseModel):
    """Request body for POST /api/sales."""

    customer_name: Optional[str] = Field(
        default=None,
        max_length=120,
        examples=["Ananya Sharma"],
    )
    payment_method: Optional[str] = Field(
        default=None,
        max_length=30,
        examples=["UPI"],
    )
    notes: Optional[str] = Field(
        default=None,
        examples=["Counter checkout"],
    )
    items: List[SaleItemCreate] = Field(
        ...,
        min_length=1,
        description="At least one product item is required.",
    )


class SaleItemResponse(BaseModel):
    """Response schema for a single line item in a sale."""

    id: int
    product_id: int
    product_name: Optional[str] = None
    quantity: int
    unit_price: Decimal
    subtotal: Decimal

    model_config = ConfigDict(from_attributes=True)


class SaleResponse(BaseModel):
    """Response schema for a complete sale with line items."""

    id: int
    customer_name: Optional[str] = None
    payment_method: Optional[str] = None
    notes: Optional[str] = None
    total_amount: Decimal
    created_at: datetime
    items: List[SaleItemResponse]

    model_config = ConfigDict(from_attributes=True)
