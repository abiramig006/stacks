"""Product database model.

Stores grocery product catalog details, pricing (in INR using Numeric/Decimal
to avoid floating-point rounding bugs), stock quantity, and reorder threshold.
"""

from sqlalchemy import (
    CheckConstraint,
    Column,
    DateTime,
    ForeignKey,
    Integer,
    Numeric,
    String,
    Text,
    func,
)
from sqlalchemy.orm import relationship, validates

from app.database import Base


class Product(Base):
    """Represents a grocery product SKU in the `products` table."""

    __tablename__ = "products"

    # Database-level constraints protect data integrity even for raw SQL inserts
    __table_args__ = (
        CheckConstraint("quantity >= 0", name="ck_products_quantity_non_negative"),
        CheckConstraint("reorder_level >= 0", name="ck_products_reorder_level_non_negative"),
        CheckConstraint("unit_price >= 0", name="ck_products_unit_price_non_negative"),
        CheckConstraint("cost_price >= 0", name="ck_products_cost_price_non_negative"),
    )

    # Primary key: unique auto-incrementing ID
    id = Column(Integer, primary_key=True, index=True)

    # Product name (e.g., "Basmati Rice (5 kg)")
    name = Column(String(150), index=True, nullable=False)

    # Optional product description
    description = Column(Text, nullable=True)

    # Foreign key linking to categories.id
    # ON DELETE RESTRICT prevents accidentally deleting a category that still has products
    category_id = Column(
        Integer,
        ForeignKey("categories.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )

    # Foreign key linking to suppliers.id
    # ON DELETE SET NULL keeps the product record if its supplier is later removed
    supplier_id = Column(
        Integer,
        ForeignKey("suppliers.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )

    # Stock Keeping Unit — unique product code (e.g., "GRC-1012")
    sku = Column(String(50), unique=True, index=True, nullable=False)

    # Selling price per unit (Numeric stores exact Decimal values, ideal for money)
    unit_price = Column(Numeric(10, 2), nullable=False)

    # Purchase/cost price per unit from the supplier
    cost_price = Column(Numeric(10, 2), nullable=False)

    # Current stock count on hand (must be >= 0)
    quantity = Column(Integer, nullable=False, default=0, server_default="0")

    # Minimum stock level before a reorder warning is triggered (must be >= 0)
    reorder_level = Column(Integer, nullable=False, default=10, server_default="10")

    # Timestamps automatically managed by PostgreSQL
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )

    # ORM relationships for easy Python navigation (e.g., product.category.name)
    category = relationship("Category", back_populates="products")
    supplier = relationship("Supplier", back_populates="products")
    inventory_transactions = relationship(
        "InventoryTransaction",
        back_populates="product",
    )

    # Application-level validation (runs in Python before hitting the database)
    @validates("quantity")
    def validate_quantity(self, _key: str, value: int) -> int:
        if value is not None and value < 0:
            raise ValueError("Product quantity cannot be negative.")
        return value

    @validates("reorder_level")
    def validate_reorder_level(self, _key: str, value: int) -> int:
        if value is not None and value < 0:
            raise ValueError("Reorder level cannot be negative.")
        return value

    @validates("unit_price", "cost_price")
    def validate_prices(self, key: str, value):
        if value is not None and value < 0:
            raise ValueError(f"{key} cannot be negative.")
        return value

    def __repr__(self) -> str:
        return f"<Product(id={self.id}, sku='{self.sku}', name='{self.name}')>"
