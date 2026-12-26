"""SQLAlchemy ORM models package.

Import every model here so SQLAlchemy registers all tables on `Base.metadata`
(useful for `Base.metadata.create_all()` and future Alembic migrations).
"""

from app.models.category import Category
from app.models.inventory_transaction import InventoryTransaction, TransactionType
from app.models.product import Product
from app.models.sale import Sale
from app.models.sale_item import SaleItem
from app.models.supplier import Supplier
from app.models.user import User

__all__ = [
    "User",
    "Category",
    "Supplier",
    "Product",
    "InventoryTransaction",
    "TransactionType",
    "Sale",
    "SaleItem",
]

