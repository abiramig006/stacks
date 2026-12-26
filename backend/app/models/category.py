"""Category database model.

Groups grocery products into logical aisles/sections such as
Dairy, Grains & Staples, Cooking Oils, Bakery, and Essentials.
"""

from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import relationship

from app.database import Base


class Category(Base):
    """Represents a product category in the `categories` table."""

    __tablename__ = "categories"

    # Primary key: unique auto-incrementing ID
    id = Column(Integer, primary_key=True, index=True)

    # Category name must be unique (e.g., "Dairy", "Grains & Staples")
    name = Column(String(100), unique=True, index=True, nullable=False)

    # Optional longer description of what belongs in this category
    description = Column(Text, nullable=True)

    # One-to-many relationship: one category can have many products.
    # `back_populates="category"` links this to `Product.category`.
    products = relationship("Product", back_populates="category")

    def __repr__(self) -> str:
        return f"<Category(id={self.id}, name='{self.name}')>"
