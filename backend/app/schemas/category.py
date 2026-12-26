"""Pydantic schemas for Category CRUD endpoints."""

from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class CategoryBase(BaseModel):
    """Shared fields and validation rules for categories."""

    name: str = Field(
        ...,
        min_length=1,
        max_length=100,
        examples=["Grains & Staples"],
        description="Unique category name.",
    )
    description: Optional[str] = Field(
        default=None,
        examples=["Rice, wheat flour, pulses, and daily staples."],
    )


class CategoryCreate(CategoryBase):
    """Request body schema for POST /api/categories."""


class CategoryUpdate(CategoryBase):
    """Request body schema for PUT /api/categories/{category_id}."""


class CategoryResponse(CategoryBase):
    """Response schema returned for category endpoints."""

    id: int

    model_config = ConfigDict(from_attributes=True)


class CategoryDeleteResponse(BaseModel):
    """Response schema returned by DELETE /api/categories/{category_id}."""

    message: str
    id: int
