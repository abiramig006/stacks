"""Pydantic schemas for Supplier CRUD endpoints."""

from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class SupplierBase(BaseModel):
    """Shared fields and validation rules for suppliers."""

    name: str = Field(
        ...,
        min_length=1,
        max_length=150,
        examples=["Shree Grain Mills"],
        description="Unique supplier or distributor name.",
    )
    contact_person: Optional[str] = Field(
        default=None,
        max_length=100,
        examples=["Rajesh Kulkarni"],
    )
    phone: Optional[str] = Field(
        default=None,
        max_length=20,
        examples=["+91-9876543210"],
    )
    email: Optional[str] = Field(
        default=None,
        max_length=255,
        examples=["orders@shreegrainmills.in"],
    )
    address: Optional[str] = Field(
        default=None,
        examples=["14 APMC Market Yard, Pune, Maharashtra"],
    )


class SupplierCreate(SupplierBase):
    """Request body schema for POST /api/suppliers."""


class SupplierUpdate(SupplierBase):
    """Request body schema for PUT /api/suppliers/{supplier_id}."""


class SupplierResponse(SupplierBase):
    """Response schema returned for supplier endpoints."""

    id: int

    model_config = ConfigDict(from_attributes=True)


class SupplierDeleteResponse(BaseModel):
    """Response schema returned by DELETE /api/suppliers/{supplier_id}."""

    message: str
    id: int
