import { Link } from 'react-router-dom';
import StatusBadge from '../common/StatusBadge';
import EmptyState from '../common/EmptyState';
import { formatINR } from '../../utils/formatCurrency';

function formatSaleDate(isoString) {
  if (!isoString) return '—';
  return new Date(isoString).toLocaleString('en-IN', {
    day: '2-digit',
    month: 'short',
    hour: '2-digit',
    minute: '2-digit',
  });
}

/**
 * Displays recent sales invoices fetched from GET /api/sales.
 */
function RecentSalesTable({ sales }) {
  const recent = sales.slice(0, 6);

  return (
    <div className="sw-card h-100">
      <div className="sw-card-header">
        <div>
          <h2 className="sw-card-title">Recent Sales</h2>
          <p className="sw-card-subtitle">Latest checkouts from PostgreSQL</p>
        </div>
        <Link to="/sales" className="btn btn-sm btn-outline-success">
          View All
        </Link>
      </div>

      {recent.length === 0 ? (
        <EmptyState
          icon="bi-receipt"
          title="No sales recorded yet"
          description="Create a checkout via POST /api/sales to see recent invoices."
        />
      ) : (
        <div className="table-responsive">
          <table className="table table-hover sw-table">
            <thead>
              <tr>
                <th>Invoice</th>
                <th>Customer</th>
                <th className="text-center">Units</th>
                <th>Payment</th>
                <th className="text-end">Total</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              {recent.map((sale) => {
                const unitCount = (sale.items || []).reduce(
                  (sum, item) => sum + item.quantity,
                  0
                );
                return (
                  <tr key={sale.id}>
                    <td>
                      <div className="fw-semibold text-dark">SALE-{sale.id}</div>
                      <div className="small text-muted">
                        {formatSaleDate(sale.created_at)}
                      </div>
                    </td>
                    <td>{sale.customer_name || 'Walk-in Customer'}</td>
                    <td className="text-center">{unitCount}</td>
                    <td>{sale.payment_method || '—'}</td>
                    <td className="text-end fw-semibold">
                      {formatINR(Number(sale.total_amount), { decimals: 2 })}
                    </td>
                    <td>
                      <StatusBadge status="Completed" />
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

export default RecentSalesTable;
