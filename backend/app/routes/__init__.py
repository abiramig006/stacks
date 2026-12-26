"""API route handlers package.

Add feature routers (for example, `stocks.py`, `auth.py`, `analysis.py`)
in this folder and include them in `app/main.py`.
"""

from app.routes.categories import router as categories_router
from app.routes.forecast import router as forecast_router
from app.routes.health import router as health_router
from app.routes.inventory import router as inventory_router
from app.routes.products import router as products_router
from app.routes.recommendations import router as recommendations_router
from app.routes.sales import router as sales_router
from app.routes.suppliers import router as suppliers_router

__all__ = [
    "health_router",
    "categories_router",
    "suppliers_router",
    "products_router",
    "inventory_router",
    "sales_router",
    "forecast_router",
    "recommendations_router",
]

