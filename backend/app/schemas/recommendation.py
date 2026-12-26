"""Pydantic schemas for AI Inventory Recommendation endpoints."""

from decimal import Decimal
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field

from app.schemas.forecast import ConfidenceLevel, RiskLevel


class RecommendationPriority(str, Enum):
    """Urgency priority for inventory restock recommendations."""

    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class InventoryRecommendationResponse(BaseModel):
    """Actionable restock recommendation for a single product."""

    product_id: int
    product_name: str
    sku: str
    current_stock: int
    reorder_level: int
    average_daily_demand: Decimal
    forecasted_demand: Decimal
    estimated_days_until_stockout: Optional[Decimal] = None
    suggested_reorder_quantity: int = Field(..., ge=0)
    risk_level: RiskLevel
    confidence: ConfidenceLevel
    priority: RecommendationPriority
    action: str
    needs_restock: bool
    reason: str
