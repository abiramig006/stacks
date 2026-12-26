import StatusBadge from '../common/StatusBadge';
import EmptyState from '../common/EmptyState';

function formatDateTime(isoString) {
  if (!isoString) return '—';
  return new Date(isoString).toLocaleString('en-IN', {
    day: '2-digit',
    month: 'short',
    hour: '2-digit',
    minute: '2-digit',
  });
}

/**
 * Displays recent STOCK_IN and STOCK_OUT movements from GET /api/inventory/transactions.
 */
function RecentTransactionsTable({ transactions, productNamesById }) {
  const recent = transactions.slice(0, 8);

  return (
    <div className="sw-card h-100">
      <div className="sw-card-header">
        <div>
          <h2 className="sw-card-title">Recent Inventory Transactions</h2>
          <p className="sw-card-subtitle">
            Latest stock-in and stock-out movements
          </p>
        </div>
        <span className="small text-muted fw-semibold">
          {transactions.length} total
        </span>
      </div>

      {recent.length === 0 ? (
        <EmptyState
          icon="bi-arrow-left-right"
          title="No inventory transactions yet"
          description="Record a stock-in, stock-out, or sale to see live stock movements."
        />
      ) : (
        <div className="table-responsive">
          <table className="table table-hover sw-table">
            <thead>
              <tr>
                <th>Product</th>
                <th>Type</th>
                <th className="text-center">Qty</th>
                <th>Reference</th>
                <th>Date</th>
              </tr>
            </thead>
            <tbody>
              {recent.map((txn) => (
                <tr key={txn.id}>
                  <td className="fw-semibold text-dark">
                    {productNamesById[txn.product_id] || `Product #${txn.product_id}`}
                  </td>
                  <td>
                    <StatusBadge status={txn.transaction_type} />
                  </td>
                  <td className="text-center fw-semibold">{txn.quantity}</td>
                  <td className="small text-muted">{txn.reference || '—'}</td>
                  <td className="small text-muted">{formatDateTime(txn.created_at)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}

export default RecentTransactionsTable;
