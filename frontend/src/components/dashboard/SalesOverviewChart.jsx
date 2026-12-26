import {
  ResponsiveContainer,
  AreaChart,
  Area,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
} from 'recharts';
import EmptyState from '../common/EmptyState';
import { formatINR } from '../../utils/formatCurrency';

/**
 * Recharts area chart displaying daily sales revenue aggregated from GET /api/sales.
 */
function SalesOverviewChart({ data }) {
  return (
    <div className="sw-card h-100">
      <div className="sw-card-header">
        <div>
          <h2 className="sw-card-title">Sales Analytics</h2>
          <p className="sw-card-subtitle">Daily revenue trend from live sales (₹)</p>
        </div>
        <span className="status-badge green">Live Data</span>
      </div>

      <div className="p-3">
        {data.length === 0 ? (
          <EmptyState
            icon="bi-receipt"
            title="No sales recorded yet"
            description="Create a sale via POST /api/sales to visualize revenue trends."
          />
        ) : (
          <div style={{ width: '100%', height: 280 }}>
            <ResponsiveContainer width="100%" height="100%">
              <AreaChart data={data} margin={{ top: 10, right: 12, left: 0, bottom: 0 }}>
                <defs>
                  <linearGradient id="salesFill" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="#16a34a" stopOpacity={0.25} />
                    <stop offset="95%" stopColor="#16a34a" stopOpacity={0.02} />
                  </linearGradient>
                </defs>
                <CartesianGrid strokeDasharray="3 3" stroke="#e5e9f0" vertical={false} />
                <XAxis
                  dataKey="day"
                  tick={{ fill: '#64748b', fontSize: 12 }}
                  axisLine={false}
                  tickLine={false}
                />
                <YAxis
                  tick={{ fill: '#64748b', fontSize: 12 }}
                  axisLine={false}
                  tickLine={false}
                  tickFormatter={(value) =>
                    value >= 1000 ? `₹${(value / 1000).toFixed(1)}k` : `₹${value}`
                  }
                />
                <Tooltip
                  formatter={(value) => [formatINR(value, { decimals: 2 }), 'Sales']}
                  contentStyle={{
                    borderRadius: 10,
                    border: '1px solid #e5e9f0',
                    boxShadow: '0 6px 20px rgba(15, 23, 42, 0.08)',
                  }}
                />
                <Area
                  type="monotone"
                  dataKey="sales"
                  stroke="#16a34a"
                  strokeWidth={2.5}
                  fillOpacity={1}
                  fill="url(#salesFill)"
                />
              </AreaChart>
            </ResponsiveContainer>
          </div>
        )}
      </div>
    </div>
  );
}

export default SalesOverviewChart;
