"""Sale database model.

Represents a customer checkout/invoice header in the `sales` table.
Individual purchased products are stored in `sale_items`.
"""

from sqlalchemy import CheckConstraint, Column, DateTime, Integer, Numeric, String, Text, func
from sqlalchemy.orm import relationship

from app.database import Base


class Sale(Base):
    """Represents a completed sale transaction header in `sales`."""

    __tablename__ = "sales"

    __table_args__ = (
        CheckConstraint("total_amount >= 0", name="ck_sales_total_amount_non_negative"),
    )

    id = Column(Integer, primary_key=True, index=True)

    # Optional customer & payment details
    customer_name = Column(String(120), nullable=True)
    payment_method = Column(String(30), nullable=True)
    notes = Column(Text, nullable=True)

    # Exact total calculated on the server from unit_price * quantity of all items
    total_amount = Column(Numeric(12, 2), nullable=False, default=0, server_default="0")

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    # One-to-many relationship: one sale contains one or more sale items
    items = relationship(
        "SaleItem",
        back_populates="sale",
        cascade="all, delete-orphan",
    )

    def __repr__(self) -> str:
        return f"<Sale(id={self.id}, total_amount={self.total_amount})>"
