import {
  ResponsiveContainer,
  PieChart,
  Pie,
  Cell,
  Tooltip,
} from 'recharts';
import EmptyState from '../common/EmptyState';

/**
 * Recharts donut chart displaying live stock health computed from GET /api/products.
 */
function StockStatusChart({ data }) {
  const total = data.reduce((sum, item) => sum + item.value, 0);

  return (
    <div className="sw-card h-100">
      <div className="sw-card-header">
        <div>
          <h2 className="sw-card-title">Stock Status</h2>
          <p className="sw-card-subtitle">Live inventory breakdown</p>
        </div>
        <span className="small fw-semibold text-muted">
          {total.toLocaleString('en-IN')} SKUs
        </span>
      </div>

      <div className="p-3">
        {total === 0 ? (
          <EmptyState
            icon="bi-pie-chart"
            title="No products yet"
            description="Add grocery products to view live stock status distribution."
          />
        ) : (
          <>
            <div style={{ width: '100%', height: 210 }}>
              <ResponsiveContainer width="100%" height="100%">
                <PieChart>
                  <Pie
                    data={data}
                    dataKey="value"
                    nameKey="name"
                    cx="50%"
                    cy="50%"
                    innerRadius={58}
                    outerRadius={86}
                    paddingAngle={2}
                  >
                    {data.map((entry) => (
                      <Cell key={entry.name} fill={entry.color} />
                    ))}
                  </Pie>
                  <Tooltip
                    formatter={(value, name) => [`${value.toLocaleString('en-IN')} SKU(s)`, name]}
                    contentStyle={{
                      borderRadius: 10,
                      border: '1px solid #e5e9f0',
                      boxShadow: '0 6px 20px rgba(15, 23, 42, 0.08)',
                    }}
                  />
                </PieChart>
              </ResponsiveContainer>
            </div>

            <div className="row g-2 mt-1">
              {data.map((item) => {
                const pct = total > 0 ? ((item.value / total) * 100).toFixed(1) : '0.0';
                return (
                  <div key={item.name} className="col-6">
                    <div className="d-flex align-items-center justify-content-between small p-2 rounded bg-light">
                      <span className="d-flex align-items-center gap-2 text-dark fw-medium">
                        <span
                          style={{
                            width: 10,
                            height: 10,
                            borderRadius: '50%',
                            backgroundColor: item.color,
                            display: 'inline-block',
                          }}
                        />
                        {item.name}
                      </span>
                      <span className="text-muted fw-semibold">{pct}%</span>
                    </div>
                  </div>
                );
              })}
            </div>
          </>
        )}
      </div>
    </div>
  );
}

export default StockStatusChart;
