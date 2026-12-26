"""Rule-based AI Inventory Recommendation engine.

Reuses the Day 4 `ProductForecastResponse` output directly so forecasting
calculations live in one place (`app/ai/demand_forecaster.py`).
"""

from dataclasses import dataclass

from app.schemas.forecast import ConfidenceLevel, ProductForecastResponse, RiskLevel


@dataclass(frozen=True)
class RecommendationDecision:
    """Priority, action label, restock flag, and explanation for one product."""

    priority: str
    action: str
    needs_restock: bool
    reason: str


def build_recommendation_decision(
    forecast: ProductForecastResponse,
) -> RecommendationDecision:
    """Classify a product's reorder priority and explain the decision clearly.

    Priority rules:
    - critical: current_stock == 0 or forecast risk_level == critical
    - high: forecast risk_level == high, or current_stock <= reorder_level and reorder_qty > 0
    - medium: forecast risk_level == medium, or reorder_qty > 0
    - low: otherwise (low confidence alone NEVER triggers restocking)
    """
    stock = forecast.current_stock
    reorder_level = forecast.reorder_level
    reorder_qty = forecast.suggested_reorder_quantity
    days_left = forecast.estimated_days_until_stockout
    risk = forecast.risk_level
    confidence = forecast.confidence
    total_sold = forecast.total_units_sold
    days_with_sales = forecast.days_with_sales
    history_days = forecast.history_days
    forecast_days = forecast.forecast_days

    # 1. Classify priority & action
    if stock == 0 or risk == RiskLevel.CRITICAL:
        priority = "critical"
        action = "Restock immediately"
        needs_restock = True
        if stock == 0:
            base_reason = (
                f"Out of stock (0 units available). "
                f"Suggested reorder: {reorder_qty} unit(s)."
            )
        else:
            base_reason = (
                f"Critical stockout risk (~{days_left} days of stock remaining). "
                f"Suggested reorder: {reorder_qty} unit(s)."
            )
    elif risk == RiskLevel.HIGH or (stock <= reorder_level and reorder_qty > 0):
        priority = "high"
        action = "Reorder soon"
        needs_restock = True
        if stock <= reorder_level and days_left is not None:
            base_reason = (
                f"Stock ({stock}) is at or below reorder level ({reorder_level}) "
                f"with ~{days_left} days remaining. Suggested reorder: {reorder_qty} unit(s)."
            )
        elif stock <= reorder_level:
            base_reason = (
                f"Stock ({stock}) is at or below reorder level ({reorder_level}). "
                f"Suggested reorder: {reorder_qty} unit(s)."
            )
        else:
            base_reason = (
                f"High stockout risk (~{days_left} days remaining for {forecast_days}-day forecast). "
                f"Suggested reorder: {reorder_qty} unit(s)."
            )
    elif risk == RiskLevel.MEDIUM or reorder_qty > 0:
        priority = "medium"
        action = "Plan reorder"
        needs_restock = True
        if days_left is not None:
            base_reason = (
                f"Projected {forecast_days}-day demand ({forecast.forecasted_demand} units) "
                f"and ~{days_left} days of coverage suggest planning a reorder of {reorder_qty} unit(s)."
            )
        else:
            base_reason = (
                f"Stock is close to threshold. Plan a reorder of {reorder_qty} unit(s)."
            )
    else:
        priority = "low"
        action = "Monitor"
        needs_restock = False
        if total_sold == 0:
            base_reason = (
                f"No sales recorded in the last {history_days} day(s); "
                f"current stock ({stock}) is healthy and no purchase is recommended."
            )
        elif days_left is not None:
            base_reason = (
                f"Stock ({stock}) is healthy with ~{days_left} days of coverage "
                f"against {forecast_days}-day forecasted demand ({forecast.forecasted_demand} units)."
            )
        else:
            base_reason = f"Stock ({stock}) is healthy. Continue monitoring."

    # 2. Append transparent data-sufficiency note (never triggers restocking on its own)
    if total_sold == 0 and priority != "low":
        reason = (
            f"{base_reason} Note: No sales recorded in the last {history_days} day(s) "
            "(low forecast confidence)."
        )
    elif confidence == ConfidenceLevel.LOW and total_sold > 0:
        reason = (
            f"{base_reason} Note: Limited sales history ({days_with_sales} distinct "
            "day(s) with sales) — forecast confidence is low."
        )
    elif total_sold == 0 and priority == "low":
        reason = base_reason
    else:
        reason = base_reason

    return RecommendationDecision(
        priority=priority,
        action=action,
        needs_restock=needs_restock,
        reason=reason,
    )
