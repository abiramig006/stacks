"""API routes for AI Demand Forecasting."""

from typing import List

from fastapi import APIRouter, Depends, Path, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.forecast import ProductForecastResponse
from app.services import forecast_service

router = APIRouter(prefix="/api/forecast", tags=["Forecast"])


@router.get(
    "",
    response_model=List[ProductForecastResponse],
    summary="Forecast Demand for All Products",
    description=(
        "Calculate moving-average demand forecasts for all products based on "
        "actual sales history, sorted with critical stockout risk first."
    ),
)
def get_all_forecasts(
    history_days: int = Query(
        default=30,
        ge=1,
        le=365,
        description="Number of past days of sales history to analyze (1–365).",
    ),
    forecast_days: int = Query(
        default=7,
        ge=1,
        le=90,
        description="Number of future days to forecast (1–90).",
    ),
    db: Session = Depends(get_db),
) -> List[ProductForecastResponse]:
    return forecast_service.get_all_forecasts(
        db,
        history_days=history_days,
        forecast_days=forecast_days,
    )


@router.get(
    "/products/{product_id}",
    response_model=ProductForecastResponse,
    summary="Forecast Demand for One Product",
    description="Calculate the demand forecast for a single product by ID.",
)
def get_product_forecast(
    product_id: int = Path(..., gt=0, description="ID of the product to forecast."),
    history_days: int = Query(
        default=30,
        ge=1,
        le=365,
        description="Number of past days of sales history to analyze (1–365).",
    ),
    forecast_days: int = Query(
        default=7,
        ge=1,
        le=90,
        description="Number of future days to forecast (1–90).",
    ),
    db: Session = Depends(get_db),
) -> ProductForecastResponse:
    return forecast_service.get_product_forecast(
        db,
        product_id=product_id,
        history_days=history_days,
        forecast_days=forecast_days,
    )
