"""Pydantic schemas for health-check endpoints."""

from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    """Response model returned by GET /api/health."""

    status: str = Field(..., examples=["ok"], description="Overall API health status.")
    app: str = Field(..., examples=["StockWise AI"], description="Application name.")
    version: str = Field(..., examples=["0.1.0"], description="API version.")
    environment: str = Field(
        ...,
        examples=["development"],
        description="Current runtime environment.",
    )
    database: str = Field(
        ...,
        examples=["connected"],
        description="PostgreSQL status: connected, not_configured, or unavailable.",
    )
    database_message: str = Field(
        ...,
        examples=["PostgreSQL connection is healthy."],
        description="Human-readable status message for the database connection.",
    )
