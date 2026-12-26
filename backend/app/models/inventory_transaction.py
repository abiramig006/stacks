"""InventoryTransaction database model.

Records every stock movement (STOCK_IN or STOCK_OUT) so StockWise AI keeps
a complete audit trail of how product quantities change over time.
"""

from enum import Enum

from sqlalchemy import (
    CheckConstraint,
    Column,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    func,
)
from sqlalchemy.orm import relationship, validates

from app.database import Base


class TransactionType(str, Enum):
    """Allowed inventory transaction types."""

    STOCK_IN = "STOCK_IN"
    STOCK_OUT = "STOCK_OUT"


class InventoryTransaction(Base):
    """Represents a stock-in or stock-out event in `inventory_transactions`."""

    __tablename__ = "inventory_transactions"

    __table_args__ = (
        CheckConstraint(
            "transaction_type IN ('STOCK_IN', 'STOCK_OUT')",
            name="ck_inventory_transactions_type_valid",
        ),
        CheckConstraint(
            "quantity > 0",
            name="ck_inventory_transactions_quantity_positive",
        ),
    )

    id = Column(Integer, primary_key=True, index=True)

    # Foreign key linking to products.id
    # ON DELETE RESTRICT preserves audit history for products that have stock logs
    product_id = Column(
        Integer,
        ForeignKey("products.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )

    # "STOCK_IN" or "STOCK_OUT"
    transaction_type = Column(String(20), nullable=False, index=True)

    # Always a positive integer (direction is determined by transaction_type)
    quantity = Column(Integer, nullable=False)

    # Optional reference code (e.g., PO number, invoice ID, manual adjustment)
    reference = Column(String(100), nullable=True)

    # Optional human-readable notes
    notes = Column(Text, nullable=True)

    # Automatically set by PostgreSQL when the transaction is recorded
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    # Relationship back to the Product
    product = relationship("Product", back_populates="inventory_transactions")

    @validates("quantity")
    def validate_quantity(self, _key: str, value: int) -> int:
        if value is not None and value <= 0:
            raise ValueError("Transaction quantity must be greater than zero.")
        return value

    @validates("transaction_type")
    def validate_transaction_type(self, _key: str, value: str) -> str:
        allowed = {t.value for t in TransactionType}
        val = value.value if isinstance(value, TransactionType) else value
        if val not in allowed:
            raise ValueError(f"transaction_type must be one of {sorted(allowed)}.")
        return val

    def __repr__(self) -> str:
        return (
            f"<InventoryTransaction(id={self.id}, product_id={self.product_id}, "
            f"type='{self.transaction_type}', quantity={self.quantity})>"
        )
