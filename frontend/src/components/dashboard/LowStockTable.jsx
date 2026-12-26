import { Link } from 'react-router-dom';
import StatusBadge from '../common/StatusBadge';
import EmptyState from '../common/EmptyState';

/**
 * Displays low-stock & out-of-stock products fetched from GET /api/inventory/low-stock.
 */
function LowStockTable({ products }) {
  return (
    <div className="sw-card h-100">
      <div className="sw-card-header">
        <div>
          <h2 className="sw-card-title">Low Stock Products</h2>
          <p className="sw-card-subtitle">Items at or below reorder threshold</p>
        </div>
        <Link to="/stockout-alerts" className="btn btn-sm btn-outline-success">
          View Alerts
        </Link>
      </div>

      {products.length === 0 ? (
        <EmptyState
          icon="bi-check-circle"
          title="All products are well stocked"
          description="No items are currently at or below their reorder level."
        />
      ) : (
        <div className="table-responsive">
          <table className="table table-hover sw-table">
            <thead>
              <tr>
                <th>Product</th>
                <th>SKU</th>
                <th>Stock Level</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              {products.map((item) => {
                const denom = Math.max(1, item.reorder_level);
                const pct = Math.min(100, Math.round((item.quantity / denom) * 100));
                const isOut = item.quantity === 0;
                const status = isOut ? 'Out of Stock' : 'Low Stock';
                const barColor = isOut ? '#dc2626' : '#d97706';

                return (
                  <tr key={item.id}>
                    <td className="fw-semibold text-dark">{item.name}</td>
                    <td className="small text-muted">{item.sku}</td>
                    <td>
                      <div className="d-flex align-items-center gap-2">
                        <span className="fw-semibold" style={{ minWidth: 52 }}>
                          {item.quantity} / {item.reorder_level}
                        </span>
                        <div className="stock-progress d-none d-sm-block">
                          <div
                            className="stock-progress-fill"
                            style={{ width: `${pct}%`, backgroundColor: barColor }}
                          />
                        </div>
                      </div>
                    </td>
                    <td>
                      <StatusBadge status={status} />
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}

export default LowStockTable;
