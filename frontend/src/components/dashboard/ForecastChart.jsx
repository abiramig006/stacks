import {
  ResponsiveContainer,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
} from 'recharts';
import EmptyState from '../common/EmptyState';

/**
 * Recharts bar chart comparing Current Stock vs 7-Day Forecasted Demand
 * using live data from GET /api/forecast.
 */
function ForecastChart({ forecasts }) {
  const chartData = forecasts.slice(0, 8).map((item) => ({
    name:
      item.product_name.length > 18
        ? `${item.product_name.slice(0, 18)}…`
        : item.product_name,
    currentStock: item.current_stock,
    forecastedDemand: Number(item.forecasted_demand),
  }));

  return (
    <div className="sw-card h-100">
      <div className="sw-card-header">
        <div>
          <h2 className="sw-card-title">Demand Forecast (7-Day)</h2>
          <p className="sw-card-subtitle">
            Current stock vs projected demand from sales history
          </p>
        </div>
        <span className="status-badge green">AI Forecast</span>
      </div>

      <div className="p-3">
        {chartData.length === 0 ? (
          <EmptyState
            icon="bi-graph-up-arrow"
            title="No forecast data yet"
            description="Add products and record sales to generate 7-day demand forecasts."
          />
        ) : (
          <div style={{ width: '100%', height: 280 }}>
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={chartData} margin={{ top: 10, right: 12, left: 0, bottom: 0 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#e5e9f0" vertical={false} />
                <XAxis
                  dataKey="name"
                  tick={{ fill: '#64748b', fontSize: 12 }}
                  axisLine={false}
                  tickLine={false}
                />
                <YAxis
                  tick={{ fill: '#64748b', fontSize: 12 }}
                  axisLine={false}
                  tickLine={false}
                />
                <Tooltip
                  contentStyle={{
                    borderRadius: 10,
                    border: '1px solid #e5e9f0',
                    boxShadow: '0 6px 20px rgba(15, 23, 42, 0.08)',
                  }}
                />
                <Legend wrapperStyle={{ fontSize: 12 }} />
                <Bar
                  dataKey="currentStock"
                  name="Current Stock"
                  fill="#0f172a"
                  radius={[6, 6, 0, 0]}
                />
                <Bar
                  dataKey="forecastedDemand"
                  name="7-Day Forecast"
                  fill="#16a34a"
                  radius={[6, 6, 0, 0]}
                />
              </BarChart>
            </ResponsiveContainer>
          </div>
        )}
      </div>
    </div>
  );
}

export default ForecastChart;
