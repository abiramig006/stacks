"""Pydantic schemas for Product CRUD endpoints.

Separating request schemas (input validation) from response schemas
(output formatting) keeps the API contract clear and secure.
"""

from datetime import datetime
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class ProductBase(BaseModel):
    """Shared fields and validation rules for creating/updating a product."""

    name: str = Field(..., min_length=1, max_length=150, examples=["Basmati Rice (5 kg)"])
    description: Optional[str] = Field(
        default=None,
        examples=["Aged long-grain basmati rice for everyday cooking."],
    )
    category_id: int = Field(..., gt=0, examples=[1])
    supplier_id: Optional[int] = Field(default=None, gt=0, examples=[1])
    sku: str = Field(..., min_length=1, max_length=50, examples=["GRC-1012"])
    unit_price: Decimal = Field(
        ...,
        ge=0,
        max_digits=10,
        decimal_places=2,
        examples=["599.00"],
        description="Selling price per unit in INR (must be >= 0).",
    )
    cost_price: Decimal = Field(
        ...,
        ge=0,
        max_digits=10,
        decimal_places=2,
        examples=["490.00"],
        description="Purchase cost per unit in INR (must be >= 0).",
    )
    quantity: int = Field(
        default=0,
        ge=0,
        examples=[25],
        description="Current stock quantity (must be >= 0).",
    )
    reorder_level: int = Field(
        default=10,
        ge=0,
        examples=[10],
        description="Minimum stock threshold before reordering (must be >= 0).",
    )


class ProductCreate(ProductBase):
    """Request body schema for POST /api/products."""


class ProductUpdate(ProductBase):
    """Request body schema for PUT /api/products/{product_id}."""


class ProductResponse(ProductBase):
    """Response schema returned for product API endpoints."""

    id: int
    created_at: datetime
    updated_at: datetime

    # Allows Pydantic to read values directly from SQLAlchemy ORM objects
    model_config = ConfigDict(from_attributes=True)


class ProductDeleteResponse(BaseModel):
    """Response schema returned by DELETE /api/products/{product_id}."""

    message: str
    id: int
