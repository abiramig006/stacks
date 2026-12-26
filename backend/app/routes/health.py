"""Health-check routes for monitoring API and database status."""

from fastapi import APIRouter

from app.config import settings
from app.database import check_db_connection
from app.schemas.health import HealthResponse

# All routes in this router will live under /api
router = APIRouter(prefix="/api", tags=["Health"])


@router.get(
    "/health",
    response_model=HealthResponse,
    summary="Health Check",
    description="Verify that the StockWise AI FastAPI backend is running.",
)
def health_check() -> HealthResponse:
    """Return the API status along with the current PostgreSQL status.

    Note: The endpoint returns HTTP 200 even if PostgreSQL is not configured
    yet so you can confirm the FastAPI server itself is up and running.
    """
    db_status, db_message = check_db_connection()

    return HealthResponse(
        status="ok",
        app=settings.APP_NAME,
        version=settings.APP_VERSION,
        environment=settings.ENVIRONMENT,
        database=db_status,
        database_message=db_message,
    )
