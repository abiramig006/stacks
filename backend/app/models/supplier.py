"""Supplier database model.

Stores vendor and distributor contact information for grocery restocking.
"""

from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import relationship

from app.database import Base


class Supplier(Base):
    """Represents a grocery supplier/vendor in the `suppliers` table."""

    __tablename__ = "suppliers"

    # Primary key: unique auto-incrementing ID
    id = Column(Integer, primary_key=True, index=True)

    # Company or distributor name (required)
    name = Column(String(150), unique=True, index=True, nullable=False)

    # Primary contact person at the supplier
    contact_person = Column(String(100), nullable=True)

    # Contact phone number
    phone = Column(String(20), nullable=True)

    # Contact email address
    email = Column(String(255), nullable=True)

    # Full business/warehouse address
    address = Column(Text, nullable=True)

    # One-to-many relationship: one supplier can supply many products.
    # `back_populates="supplier"` links this to `Product.supplier`.
    products = relationship("Product", back_populates="supplier")

    def __repr__(self) -> str:
        return f"<Supplier(id={self.id}, name='{self.name}')>"
