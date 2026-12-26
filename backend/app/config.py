"""Application configuration loaded from environment variables.

This module uses Pydantic Settings so configuration values are:
- Read automatically from a `.env` file (during local development)
- Read from real environment variables (in production/Docker)
- Validated with proper Python types
"""

from functools import lru_cache
from typing import List, Optional, Union

from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy.engine import URL


class Settings(BaseSettings):
    """Central settings for the StockWise AI backend."""

    # General app metadata
    APP_NAME: str = "StockWise AI"
    APP_VERSION: str = "0.1.0"
    ENVIRONMENT: str = "development"
    DEBUG: bool = True

    # PostgreSQL connection settings
    # Option 1 (recommended): Set DATABASE_URL directly in your .env file.
    # Option 2: Set the individual DB_* variables below.
    # Never hardcode real passwords in source code!
    DATABASE_URL: Optional[str] = None
    DB_HOST: str = "localhost"
    DB_PORT: int = 5432
    DB_NAME: str = "stockwise_ai"
    DB_USER: str = "postgres"
    DB_PASSWORD: Optional[str] = None

    # Comma-separated list of allowed frontend origins for CORS
    CORS_ORIGINS: str = (
        "http://localhost:3000,"
        "http://127.0.0.1:3000,"
        "http://localhost:5173,"
        "http://127.0.0.1:5173"
    )

    # Tell Pydantic to load variables from backend/.env if it exists
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",
    )

    @property
    def cors_origins_list(self) -> List[str]:
        """Convert the comma-separated CORS_ORIGINS string into a list."""
        return [
            origin.strip()
            for origin in self.CORS_ORIGINS.split(",")
            if origin.strip()
        ]

    @property
    def sqlalchemy_database_url(self) -> Optional[Union[str, URL]]:
        """Build the SQLAlchemy PostgreSQL connection URL from env vars.

        - If DATABASE_URL is non-blank, it is used as-is.
        - Otherwise, if DB_PASSWORD is set, SQLAlchemy's URL.create() builds
          the URL from DB_HOST, DB_PORT, DB_NAME, DB_USER, and DB_PASSWORD,
          safely handling any special characters in the password.
        - Returns None if neither is configured so the app can still start.
        """
        if self.DATABASE_URL and self.DATABASE_URL.strip():
            return self.DATABASE_URL.strip()

        # Use SQLAlchemy's URL.create() so special characters like @, #, :, /
        # in passwords or usernames are handled safely without manual escaping.
        if self.DB_PASSWORD is not None and self.DB_PASSWORD != "":
            return URL.create(
                drivername="postgresql+psycopg2",
                username=self.DB_USER,
                password=self.DB_PASSWORD,
                host=self.DB_HOST,
                port=self.DB_PORT,
                database=self.DB_NAME,
            )

        return None


@lru_cache()
def get_settings() -> Settings:
    """Return a cached Settings instance so `.env` is only read once."""
    return Settings()


# Shared settings object imported across the app
settings = get_settings()
