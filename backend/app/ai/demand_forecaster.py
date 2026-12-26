"""Demand forecasting calculation logic for StockWise AI.

This module uses a clean, explainable moving-average baseline built purely
from actual historical sales (`SaleItem` + `Sale`). Using Python's `Decimal`
avoids binary floating-point rounding quirks.
"""

from dataclasses import dataclass
from decimal import Decimal, ROUND_CEILING, ROUND_HALF_UP
from typing import Optional

ZERO = Decimal("0")
TWO_PLACES = Decimal("0.01")
ONE_PLACE = Decimal("0.1")


@dataclass(frozen=True)
class ForecastMetrics:
    """Computed demand and stockout-risk metrics for a single product."""

    average_daily_demand: Decimal
    forecasted_demand: Decimal
    estimated_days_until_stockout: Optional[Decimal]
    suggested_reorder_quantity: int
    risk_level: str
    confidence: str


def calculate_demand_forecast(
    *,
    current_stock: int,
    reorder_level: int,
    total_units_sold: int,
    days_with_sales: int,
    history_days: int,
    forecast_days: int,
) -> ForecastMetrics:
    """Calculate moving-average demand forecast and stockout risk.

    Formulas:
    - average_daily_demand = total_units_sold / history_days
    - forecasted_demand = average_daily_demand * forecast_days
    - estimated_days_until_stockout = current_stock / average_daily_demand
      (None when average_daily_demand is 0)
    - suggested_reorder_quantity = max(0, ceil(forecasted_demand + reorder_level - current_stock))
    """
    if history_days <= 0:
        raise ValueError("history_days must be greater than zero.")
    if forecast_days <= 0:
        raise ValueError("forecast_days must be greater than zero.")

    sold_dec = Decimal(max(0, total_units_sold))
    history_dec = Decimal(history_days)
    forecast_dec = Decimal(forecast_days)
    stock_dec = Decimal(max(0, current_stock))
    reorder_dec = Decimal(max(0, reorder_level))

    # Keep exact Decimal during intermediate calculations
    avg_daily_exact = sold_dec / history_dec
    forecast_exact = avg_daily_exact * forecast_dec

    # Rounded display values
    average_daily_demand = avg_daily_exact.quantize(TWO_PLACES, rounding=ROUND_HALF_UP)
    forecasted_demand = forecast_exact.quantize(TWO_PLACES, rounding=ROUND_HALF_UP)

    # Days until stockout (None when there is no recorded demand)
    if avg_daily_exact > ZERO:
        days_until_stockout = (stock_dec / avg_daily_exact).quantize(
            ONE_PLACE, rounding=ROUND_HALF_UP
        )
    else:
        days_until_stockout = None

    # Suggested reorder quantity using Decimal ceiling so whole units are rounded up cleanly
    raw_reorder = forecast_exact + reorder_dec - stock_dec
    if raw_reorder > ZERO:
        suggested_reorder_quantity = int(raw_reorder.to_integral_value(rounding=ROUND_CEILING))
    else:
        suggested_reorder_quantity = 0

    # Risk classification
    if current_stock == 0 or (days_until_stockout is not None and days_until_stockout < Decimal("3")):
        risk_level = "critical"
    elif days_until_stockout is not None and days_until_stockout < Decimal("7"):
        risk_level = "high"
    elif days_until_stockout is not None and days_until_stockout <= Decimal("14"):
        risk_level = "medium"
    else:
        risk_level = "low"

    # Data-sufficiency confidence rating based on distinct sales days
    if days_with_sales < 3:
        confidence = "low"
    elif days_with_sales < 14:
        confidence = "medium"
    else:
        confidence = "high"

    return ForecastMetrics(
        average_daily_demand=average_daily_demand,
        forecasted_demand=forecasted_demand,
        estimated_days_until_stockout=days_until_stockout,
        suggested_reorder_quantity=suggested_reorder_quantity,
        risk_level=risk_level,
        confidence=confidence,
    )
