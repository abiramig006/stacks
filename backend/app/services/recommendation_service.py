"""Service layer for AI Inventory Recommendations.

Strictly reuses `forecast_service.py` so forecasting calculations are never
duplicated. Guarantees at most one recommendation per product ID.
"""

from decimal import Decimal
from typing import Dict, List, Set

from sqlalchemy.orm import Session

from app.ai.recommendation_engine import build_recommendation_decision
from app.schemas.forecast import ProductForecastResponse
from app.schemas.recommendation import (
    InventoryRecommendationResponse,
    RecommendationPriority,
)
from app.services import forecast_service

_PRIORITY_SORT_ORDER: Dict[str, int] = {
    "critical": 0,
    "high": 1,
    "medium": 2,
    "low": 3,
}


def _to_recommendation(
    forecast: ProductForecastResponse,
) -> InventoryRecommendationResponse:
    """Transform a forecast response into a prioritized recommendation."""
    decision = build_recommendation_decision(forecast)
    return InventoryRecommendationResponse(
        product_id=forecast.product_id,
        product_name=forecast.product_name,
        sku=forecast.sku,
        current_stock=forecast.current_stock,
        reorder_level=forecast.reorder_level,
        average_daily_demand=forecast.average_daily_demand,
        forecasted_demand=forecast.forecasted_demand,
        estimated_days_until_stockout=forecast.estimated_days_until_stockout,
        suggested_reorder_quantity=forecast.suggested_reorder_quantity,
        risk_level=forecast.risk_level,
        confidence=forecast.confidence,
        priority=RecommendationPriority(decision.priority),
        action=decision.action,
        needs_restock=decision.needs_restock,
        reason=decision.reason,
    )


def _priority_sort_key(item: InventoryRecommendationResponse):
    """Sort critical -> high -> medium -> low, then soonest stockout first."""
    days = (
        item.estimated_days_until_stockout
        if item.estimated_days_until_stockout is not None
        else Decimal("999999")
    )
    return (
        _PRIORITY_SORT_ORDER.get(item.priority.value, 99),
        days,
        -item.suggested_reorder_quantity,
        item.product_id,
    )


def get_product_recommendation(
    db: Session,
    product_id: int,
    history_days: int = 30,
    forecast_days: int = 7,
) -> InventoryRecommendationResponse:
    """Return the inventory recommendation for one product (404 if missing)."""
    forecast = forecast_service.get_product_forecast(
        db,
        product_id=product_id,
        history_days=history_days,
        forecast_days=forecast_days,
    )
    return _to_recommendation(forecast)


def get_all_recommendations(
    db: Session,
    history_days: int = 30,
    forecast_days: int = 7,
    only_actionable: bool = False,
) -> List[InventoryRecommendationResponse]:
    """Return deduplicated, prioritized recommendations for all products."""
    forecasts = forecast_service.get_all_forecasts(
        db,
        history_days=history_days,
        forecast_days=forecast_days,
    )

    recommendations: List[InventoryRecommendationResponse] = []
    seen_product_ids: Set[int] = set()

    for forecast in forecasts:
        # Ensure exactly one recommendation per product ID
        if forecast.product_id in seen_product_ids:
            continue
        seen_product_ids.add(forecast.product_id)

        rec = _to_recommendation(forecast)
        if only_actionable and not rec.needs_restock:
            continue
        recommendations.append(rec)

    recommendations.sort(key=_priority_sort_key)
    return recommendations
