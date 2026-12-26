import { useCallback, useEffect, useMemo, useState } from 'react';
import LoadingState from '../components/common/LoadingState';
import ErrorState from '../components/common/ErrorState';
import SummaryCard from '../components/dashboard/SummaryCard';
import SalesOverviewChart from '../components/dashboard/SalesOverviewChart';
import StockStatusChart from '../components/dashboard/StockStatusChart';
import ForecastChart from '../components/dashboard/ForecastChart';
import RecommendationsTable from '../components/dashboard/RecommendationsTable';
import RecentSalesTable from '../components/dashboard/RecentSalesTable';
import LowStockTable from '../components/dashboard/LowStockTable';
import RecentTransactionsTable from '../components/dashboard/RecentTransactionsTable';
import { fetchDashboardData } from '../services/api';
import { formatINR } from '../utils/formatCurrency';

/**
 * Day 6 Dashboard & Analytics page.
 * Fetches 100% live PostgreSQL-backed data from the FastAPI backend.
 * Zero hardcoded or demo data is used here.
 */
function DashboardPage() {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [lastUpdated, setLastUpdated] = useState(null);

  const loadDashboard = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const result = await fetchDashboardData();
      setData(result);
      setLastUpdated(new Date());
    } catch (err) {
      const message =
        err.response?.data?.message ||
        err.message ||
        'Could not reach the FastAPI backend.';
      setError(message);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    loadDashboard();
  }, [loadDashboard]);

  // Derived KPI metrics from live PostgreSQL responses
  const metrics = useMemo(() => {
    if (!data) return null;
    const { products, lowStock, sales } = data;

    const totalProducts = products.length;
    const totalStock = products.reduce((sum, p) => sum + Number(p.quantity), 0);
    const lowStockCount = lowStock.length;
    const inventoryValue = products.reduce(
      (sum, p) => sum + Number(p.quantity) * Number(p.cost_price),
      0
    );
    const outOfStockCount = products.filter((p) => Number(p.quantity) === 0).length;
    const inStockHealthy = products.filter(
      (p) => Number(p.quantity) > Number(p.reorder_level)
    ).length;
    const lowStockOnly = products.filter(
      (p) => Number(p.quantity) > 0 && Number(p.quantity) <= Number(p.reorder_level)
    ).length;

    const totalRevenue = sales.reduce((sum, s) => sum + Number(s.total_amount), 0);

    // Aggregate daily sales revenue in chronological order
    const dailyMap = new Map();
    sales.forEach((sale) => {
      const dayKey = new Date(sale.created_at).toLocaleDateString('en-IN', {
        day: '2-digit',
        month: 'short',
      });
      dailyMap.set(dayKey, (dailyMap.get(dayKey) || 0) + Number(sale.total_amount));
    });
    const salesChartData = Array.from(dailyMap.entries())
      .map(([day, total]) => ({ day, sales: Number(total.toFixed(2)) }))
      .reverse();

    const stockStatusData = [
      { name: 'In Stock', value: inStockHealthy, color: '#16a34a' },
      { name: 'Low Stock', value: lowStockOnly, color: '#d97706' },
      { name: 'Out of Stock', value: outOfStockCount, color: '#dc2626' },
    ];

    const productNamesById = {};
    products.forEach((p) => {
      productNamesById[p.id] = p.name;
    });

    return {
      cards: [
        {
          id: 'total-products',
          label: 'Total Products',
          value: totalProducts.toLocaleString('en-IN'),
          change: `${outOfStockCount} out of stock`,
          trend: outOfStockCount > 0 ? 'danger' : 'up',
          icon: 'bi-box-seam',
          color: 'green',
        },
        {
          id: 'total-stock',
          label: 'Total Stock Units',
          value: totalStock.toLocaleString('en-IN'),
          change: `Total sales: ${formatINR(totalRevenue, { decimals: 2 })}`,
          trend: 'up',
          icon: 'bi-boxes',
          color: 'navy',
        },
        {
          id: 'low-stock',
          label: 'Low Stock Products',
          value: lowStockCount.toLocaleString('en-IN'),
          change: lowStockCount > 0 ? 'Reorder recommended' : 'All stock healthy',
          trend: lowStockCount > 0 ? 'warning' : 'up',
          icon: 'bi-exclamation-triangle',
          color: 'amber',
        },
        {
          id: 'inventory-value',
          label: 'Inventory Value (Cost)',
          value: formatINR(inventoryValue, { decimals: 2 }),
          change: 'Calculated from PostgreSQL',
          trend: 'up',
          icon: 'bi-currency-rupee',
          color: 'green',
        },
      ],
      salesChartData,
      stockStatusData,
      productNamesById,
    };
  }, [data]);

  if (loading && !data) {
    return <LoadingState />;
  }

  if (error && !data) {
    return <ErrorState message={error} onRetry={loadDashboard} />;
  }

  return (
    <div className="container-fluid p-0">
      {/* Live status & refresh bar */}
      <div className="d-flex align-items-center justify-content-between flex-wrap gap-2 mb-3">
        <div className="small text-muted">
          Showing live PostgreSQL data
          {lastUpdated && (
            <> • Updated {lastUpdated.toLocaleTimeString('en-IN')}</>
          )}
        </div>
        <button
          type="button"
          className="btn btn-sm btn-outline-success"
          onClick={loadDashboard}
          disabled={loading}
        >
          <i className={`bi bi-arrow-clockwise me-1 ${loading ? 'spin' : ''}`} />
          {loading ? 'Refreshing...' : 'Refresh'}
        </button>
      </div>

      {error && (
        <div className="mb-3">
          <ErrorState
            title="Refresh failed"
            message={error}
            onRetry={loadDashboard}
          />
        </div>
      )}

      {/* Summary KPI cards */}
      <div className="row g-3 mb-4">
        {metrics.cards.map((card) => (
          <div key={card.id} className="col-12 col-sm-6 col-xl-3">
            <SummaryCard
              label={card.label}
              value={card.value}
              change={card.change}
              trend={card.trend}
              icon={card.icon}
              color={card.color}
            />
          </div>
        ))}
      </div>

      {/* Sales analytics & stock status charts */}
      <div className="row g-3 mb-4">
        <div className="col-12 col-xl-8">
          <SalesOverviewChart data={metrics.salesChartData} />
        </div>
        <div className="col-12 col-xl-4">
          <StockStatusChart data={metrics.stockStatusData} />
        </div>
      </div>

      {/* Demand forecasting visualization */}
      <div className="row g-3 mb-4">
        <div className="col-12">
          <ForecastChart forecasts={data.forecasts} />
        </div>
      </div>

      {/* AI Inventory Recommendations */}
      <div className="row g-3 mb-4">
        <div className="col-12">
          <RecommendationsTable recommendations={data.recommendations} />
        </div>
      </div>

      {/* Recent Sales & Low Stock Products */}
      <div className="row g-3 mb-4">
        <div className="col-12 col-xl-6">
          <RecentSalesTable sales={data.sales} />
        </div>
        <div className="col-12 col-xl-6">
          <LowStockTable products={data.lowStock} />
        </div>
      </div>

      {/* Recent Inventory Transactions */}
      <div className="row g-3">
        <div className="col-12">
          <RecentTransactionsTable
            transactions={data.transactions}
            productNamesById={metrics.productNamesById}
          />
        </div>
      </div>
    </div>
  );
}

export default DashboardPage;
