"""Pydantic schemas package.

Place request/response validation schemas in this folder to keep API
input and output contracts clean and well-documented.
"""

from app.schemas.category import (
    CategoryCreate,
    CategoryDeleteResponse,
    CategoryResponse,
    CategoryUpdate,
)
from app.schemas.forecast import (
    ConfidenceLevel,
    ProductForecastResponse,
    RiskLevel,
)
from app.schemas.health import HealthResponse
from app.schemas.inventory import (
    InventoryAdjustmentResponse,
    InventoryStockRequest,
    InventoryTransactionResponse,
)
from app.schemas.product import (
    ProductCreate,
    ProductDeleteResponse,
    ProductResponse,
    ProductUpdate,
)
from app.schemas.recommendation import (
    InventoryRecommendationResponse,
    RecommendationPriority,
)
from app.schemas.sale import (
    SaleCreate,
    SaleItemCreate,
    SaleItemResponse,
    SaleResponse,
)
from app.schemas.supplier import (
    SupplierCreate,
    SupplierDeleteResponse,
    SupplierResponse,
    SupplierUpdate,
)

__all__ = [
    "HealthResponse",
    "CategoryCreate",
    "CategoryUpdate",
    "CategoryResponse",
    "CategoryDeleteResponse",
    "SupplierCreate",
    "SupplierUpdate",
    "SupplierResponse",
    "SupplierDeleteResponse",
    "ProductCreate",
    "ProductUpdate",
    "ProductResponse",
    "ProductDeleteResponse",
    "InventoryStockRequest",
    "InventoryTransactionResponse",
    "InventoryAdjustmentResponse",
    "SaleItemCreate",
    "SaleCreate",
    "SaleItemResponse",
    "SaleResponse",
    "RiskLevel",
    "ConfidenceLevel",
    "ProductForecastResponse",
    "RecommendationPriority",
    "InventoryRecommendationResponse",
]

