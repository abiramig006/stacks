"""Pydantic schemas for AI Demand Forecasting endpoints."""

from decimal import Decimal
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class RiskLevel(str, Enum):
    """Stockout risk classification returned by forecasting endpoints."""

    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class ConfidenceLevel(str, Enum):
    """Forecast confidence based on number of distinct historical sales days."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class ProductForecastResponse(BaseModel):
    """7-day (or custom horizon) demand forecast response for one product."""

    product_id: int
    product_name: str
    sku: str
    current_stock: int
    reorder_level: int
    history_days: int
    forecast_days: int
    total_units_sold: int
    days_with_sales: int
    average_daily_demand: Decimal = Field(..., examples=["1.00"])
    forecasted_demand: Decimal = Field(..., examples=["7.00"])
    estimated_days_until_stockout: Optional[Decimal] = Field(
        default=None,
        examples=["20.0"],
        description="Null when average daily demand is 0.",
    )
    suggested_reorder_quantity: int = Field(..., ge=0, examples=[0])
    risk_level: RiskLevel
    confidence: ConfidenceLevel
