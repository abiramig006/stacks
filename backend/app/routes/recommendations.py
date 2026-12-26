"""API routes for AI Inventory Recommendations."""

from typing import List

from fastapi import APIRouter, Depends, Path, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.recommendation import InventoryRecommendationResponse
from app.services import recommendation_service

router = APIRouter(prefix="/api/recommendations", tags=["Recommendations"])


@router.get(
    "",
    response_model=List[InventoryRecommendationResponse],
    summary="List Inventory Recommendations",
    description=(
        "Generate deduplicated, prioritized restock recommendations for all products "
        "using Day 4 demand forecasts. Use only_actionable=true to show only items "
        "that genuinely need restocking."
    ),
)
def get_all_recommendations(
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
    only_actionable: bool = Query(
        default=False,
        description="When true, return only products where needs_restock is true.",
    ),
    db: Session = Depends(get_db),
) -> List[InventoryRecommendationResponse]:
    return recommendation_service.get_all_recommendations(
        db,
        history_days=history_days,
        forecast_days=forecast_days,
        only_actionable=only_actionable,
    )


@router.get(
    "/products/{product_id}",
    response_model=InventoryRecommendationResponse,
    summary="Get Recommendation for One Product",
    description="Return the inventory restock recommendation for a single product by ID.",
)
def get_product_recommendation(
    product_id: int = Path(..., gt=0, description="ID of the product."),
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
) -> InventoryRecommendationResponse:
    return recommendation_service.get_product_recommendation(
        db,
        product_id=product_id,
        history_days=history_days,
        forecast_days=forecast_days,
    )
