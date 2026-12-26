"""User database model.

Stores account details for StockWise AI store managers and staff.
Note: Always store a securely hashed password in `hashed_password`,
never a plain-text password.
"""

from sqlalchemy import Column, DateTime, Integer, String, func

from app.database import Base


class User(Base):
    """Represents a registered user in the `users` table."""

    __tablename__ = "users"

    # Primary key: unique auto-incrementing ID for each user
    id = Column(Integer, primary_key=True, index=True)

    # Full name of the user (required)
    name = Column(String(100), nullable=False)

    # Unique email address used for login (indexed for fast lookups)
    email = Column(String(255), unique=True, index=True, nullable=False)

    # Hashed password (never store raw passwords)
    hashed_password = Column(String(255), nullable=False)

    # Automatically set to the current database timestamp when created
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    def __repr__(self) -> str:
        return f"<User(id={self.id}, email='{self.email}')>"
