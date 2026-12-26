"""Service layer for AI Demand Forecasting.

Reads historical sales directly from `SaleItem` joined with `Sale`
(never from `InventoryTransaction`) so non-sale stock adjustments
do not distort demand forecasts.
"""

from datetime import datetime, timedelta, timezone
from decimal import Decimal
from typing import Dict, List, Optional, Tuple

from fastapi import HTTPException, status
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.ai.demand_forecaster import calculate_demand_forecast
from app.models.product import Product
from app.models.sale import Sale
from app.models.sale_item import SaleItem
from app.schemas.forecast import ConfidenceLevel, ProductForecastResponse, RiskLevel

# Lower number = higher urgency when sorting all-product forecasts
_RISK_SORT_ORDER: Dict[str, int] = {
    "critical": 0,
    "high": 1,
    "medium": 2,
    "low": 3,
}


def _build_forecast_response(
    product: Product,
    total_units_sold: int,
    days_with_sales: int,
    history_days: int,
    forecast_days: int,
) -> ProductForecastResponse:
    """Combine a Product row with sales stats and return the forecast schema."""
    metrics = calculate_demand_forecast(
        current_stock=product.quantity,
        reorder_level=product.reorder_level,
        total_units_sold=total_units_sold,
        days_with_sales=days_with_sales,
        history_days=history_days,
        forecast_days=forecast_days,
    )
    return ProductForecastResponse(
        product_id=product.id,
        product_name=product.name,
        sku=product.sku,
        current_stock=product.quantity,
        reorder_level=product.reorder_level,
        history_days=history_days,
        forecast_days=forecast_days,
        total_units_sold=total_units_sold,
        days_with_sales=days_with_sales,
        average_daily_demand=metrics.average_daily_demand,
        forecasted_demand=metrics.forecasted_demand,
        estimated_days_until_stockout=metrics.estimated_days_until_stockout,
        suggested_reorder_quantity=metrics.suggested_reorder_quantity,
        risk_level=RiskLevel(metrics.risk_level),
        confidence=ConfidenceLevel(metrics.confidence),
    )


def _fetch_sales_stats(
    db: Session,
    history_days: int,
    product_id: Optional[int] = None,
) -> Dict[int, Tuple[int, int]]:
    """Aggregate (total_units_sold, distinct_days_with_sales) per product_id."""
    cutoff = datetime.now(timezone.utc) - timedelta(days=history_days)

    query = (
        db.query(
            SaleItem.product_id,
            func.coalesce(func.sum(SaleItem.quantity), 0).label("total_units_sold"),
            func.count(func.distinct(func.date(Sale.created_at))).label("days_with_sales"),
        )
        .join(Sale, SaleItem.sale_id == Sale.id)
        .filter(Sale.created_at >= cutoff)
    )

    if product_id is not None:
        query = query.filter(SaleItem.product_id == product_id)

    rows = query.group_by(SaleItem.product_id).all()
    return {
        row.product_id: (int(row.total_units_sold), int(row.days_with_sales))
        for row in rows
    }


def _urgency_sort_key(item: ProductForecastResponse):
    """Sort critical products first, then soonest stockout, then highest reorder qty."""
    days = (
        item.estimated_days_until_stockout
        if item.estimated_days_until_stockout is not None
        else Decimal("999999")
    )
    return (
        _RISK_SORT_ORDER.get(item.risk_level.value, 99),
        days,
        -item.suggested_reorder_quantity,
        item.product_id,
    )


def get_product_forecast(
    db: Session,
    product_id: int,
    history_days: int = 30,
    forecast_days: int = 7,
) -> ProductForecastResponse:
    """Return the demand forecast for a single product (404 if missing)."""
    product = db.query(Product).filter(Product.id == product_id).first()
    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with id {product_id} not found.",
        )

    stats = _fetch_sales_stats(db, history_days=history_days, product_id=product_id)
    total_sold, days_with_sales = stats.get(product_id, (0, 0))

    return _build_forecast_response(
        product=product,
        total_units_sold=total_sold,
        days_with_sales=days_with_sales,
        history_days=history_days,
        forecast_days=forecast_days,
    )


def get_all_forecasts(
    db: Session,
    history_days: int = 30,
    forecast_days: int = 7,
) -> List[ProductForecastResponse]:
    """Return demand forecasts for all products sorted by urgency."""
    products = db.query(Product).all()
    stats = _fetch_sales_stats(db, history_days=history_days)

    forecasts = [
        _build_forecast_response(
            product=product,
            total_units_sold=stats.get(product.id, (0, 0))[0],
            days_with_sales=stats.get(product.id, (0, 0))[1],
            history_days=history_days,
            forecast_days=forecast_days,
        )
        for product in products
    ]
    forecasts.sort(key=_urgency_sort_key)
    return forecasts
