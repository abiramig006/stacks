"""SaleItem database model.

Represents a single product line item inside a Sale.
Stores `unit_price` as a snapshot at checkout time so future price changes
do not alter historical sales records.
"""

from sqlalchemy import CheckConstraint, Column, ForeignKey, Integer, Numeric
from sqlalchemy.orm import relationship

from app.database import Base


class SaleItem(Base):
    """Represents one line item in the `sale_items` table."""

    __tablename__ = "sale_items"

    __table_args__ = (
        CheckConstraint("quantity > 0", name="ck_sale_items_quantity_positive"),
        CheckConstraint("unit_price >= 0", name="ck_sale_items_unit_price_non_negative"),
        CheckConstraint("subtotal >= 0", name="ck_sale_items_subtotal_non_negative"),
    )

    id = Column(Integer, primary_key=True, index=True)

    # Foreign key linking to sales.id
    sale_id = Column(
        Integer,
        ForeignKey("sales.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    # Foreign key linking to products.id
    # ON DELETE RESTRICT protects historical sales records
    product_id = Column(
        Integer,
        ForeignKey("products.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )

    quantity = Column(Integer, nullable=False)
    unit_price = Column(Numeric(10, 2), nullable=False)
    subtotal = Column(Numeric(12, 2), nullable=False)

    sale = relationship("Sale", back_populates="items")
    product = relationship("Product")

    def __repr__(self) -> str:
        return (
            f"<SaleItem(id={self.id}, sale_id={self.sale_id}, "
            f"product_id={self.product_id}, quantity={self.quantity})>"
        )
