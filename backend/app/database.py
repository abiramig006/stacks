"""Database setup and session management using SQLAlchemy.

How SQLAlchemy connects to PostgreSQL:
1. `engine` manages the connection pool to PostgreSQL.
2. `SessionLocal` creates a new database session for each API request.
3. `Base` is the parent class for all ORM table models in `app/models/`.
4. `get_db()` is a FastAPI dependency that opens a session, gives it to
   your route function, and guarantees it is closed when the request ends.
"""

import logging
from typing import Generator, Optional, Tuple

from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session, declarative_base, sessionmaker

from app.config import settings

logger = logging.getLogger(__name__)

# Base class that all future database models (in app/models/) will inherit from
Base = declarative_base()

# Engine and SessionLocal are initialized only when a database URL is configured
engine: Optional[Engine] = None
SessionLocal: Optional[sessionmaker] = None

_database_url = settings.sqlalchemy_database_url

if _database_url:
    try:
        # pool_pre_ping=True checks that a pooled connection is still alive
        # before using it, preventing errors after idle timeouts.
        engine = create_engine(
            _database_url,
            pool_pre_ping=True,
            future=True,
        )
        SessionLocal = sessionmaker(
            autocommit=False,
            autoflush=False,
            bind=engine,
        )
        logger.info("SQLAlchemy database engine configured.")
    except Exception as exc:
        # Log the error type without printing sensitive credentials
        logger.error("Failed to configure database engine: %s", type(exc).__name__)
        engine = None
        SessionLocal = None
else:
    logger.warning(
        "Database is not configured yet. Set DATABASE_URL (or DB_PASSWORD) in "
        "your .env file to enable PostgreSQL connectivity."
    )


def get_db() -> Generator[Session, None, None]:
    """FastAPI dependency that yields a database session per request.

    Example usage in a route:
        @router.get("/items")
        def list_items(db: Session = Depends(get_db)):
            ...
    """
    if SessionLocal is None:
        raise RuntimeError(
            "Database is not configured. Please set DATABASE_URL or DB_* "
            "environment variables in your .env file."
        )

    db = SessionLocal()
    try:
        yield db
    finally:
        # Always close the session so connections return to the pool
        db.close()


def check_db_connection() -> Tuple[str, str]:
    """Safely test whether PostgreSQL is reachable.

    Returns a tuple of (status, detail):
    - ("connected", "PostgreSQL connection is healthy.")
    - ("not_configured", "DATABASE_URL is not set in environment variables.")
    - ("unavailable", "Could not connect to PostgreSQL.")
    """
    if engine is None:
        return (
            "not_configured",
            "Database is not configured. Set DB_HOST/DB_PORT/DB_NAME/DB_USER/DB_PASSWORD "
            "or DATABASE_URL in your .env file.",
        )

    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        return ("connected", "PostgreSQL connection is healthy.")
    except SQLAlchemyError as exc:
        # Log details on the server, return a safe generic message to clients
        logger.warning("Database health check failed: %s", type(exc).__name__)
        return ("unavailable", "Could not connect to PostgreSQL.")
    except Exception as exc:
        logger.warning("Unexpected error during database check: %s", type(exc).__name__)
        return ("unavailable", "Could not connect to PostgreSQL.")
