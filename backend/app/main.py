"""Main entry point for the StockWise AI FastAPI backend.

Start the development server from the `backend/` folder with:
    uvicorn app.main:app --reload
"""

import logging

from fastapi import FastAPI, Request, status
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.config import settings
from app.routes import (
    categories_router,
    forecast_router,
    health_router,
    inventory_router,
    products_router,
    recommendations_router,
    sales_router,
    suppliers_router,
)

# Configure basic logging so startup and error messages are easy to read
logging.basicConfig(
    level=logging.INFO if not settings.DEBUG else logging.DEBUG,
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)

# Create the FastAPI application instance
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Backend API foundation for StockWise AI.",
    docs_url="/docs",    # Interactive Swagger UI
    redoc_url="/redoc",  # Alternative ReDoc documentation
)

# ---------------------------------------------------------------------------
# CORS Middleware (Cross-Origin Resource Sharing)
# ---------------------------------------------------------------------------
# Allows your React frontend (running on a different port like 3000 or 5173)
# to make HTTP requests to this FastAPI backend during development.
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---------------------------------------------------------------------------
# Global Exception Handlers
# ---------------------------------------------------------------------------
# These handlers catch errors consistently and return clean JSON responses
# without accidentally leaking internal stack traces or credentials.

@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request: Request, exc: StarletteHTTPException):
    """Handle standard HTTP errors (e.g., 404 Not Found, 401 Unauthorized)."""
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": "http_error",
            "message": exc.detail,
        },
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """Handle Pydantic validation errors when request data is invalid."""
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        content={
            "error": "validation_error",
            "message": "Invalid request data.",
            "details": jsonable_encoder(exc.errors()),
        },
    )


@app.exception_handler(SQLAlchemyError)
async def database_exception_handler(request: Request, exc: SQLAlchemyError):
    """Handle database errors safely without exposing SQL/credential details."""
    logger.exception("Database error while handling %s %s", request.method, request.url.path)
    return JSONResponse(
        status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
        content={
            "error": "database_error",
            "message": "A database error occurred. Please check database connectivity.",
        },
    )


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception):
    """Catch-all handler for unexpected server errors."""
    logger.exception("Unhandled error while handling %s %s", request.method, request.url.path)
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "error": "internal_server_error",
            "message": "An unexpected error occurred on the server.",
        },
    )


# ---------------------------------------------------------------------------
# Register API Routers
# ---------------------------------------------------------------------------
app.include_router(health_router)
app.include_router(categories_router)
app.include_router(suppliers_router)
app.include_router(products_router)
app.include_router(inventory_router)
app.include_router(sales_router)
app.include_router(forecast_router)
app.include_router(recommendations_router)


@app.get("/", tags=["Root"])
def read_root():
    """Simple welcome message for the root URL."""
    return {
        "message": f"Welcome to {settings.APP_NAME} API",
        "health": "/api/health",
        "docs": "/docs",
    }
