import StatusBadge from '../common/StatusBadge';
import EmptyState from '../common/EmptyState';

/**
 * Displays prioritized AI Inventory Recommendations from GET /api/recommendations.
 */
function RecommendationsTable({ recommendations }) {
  return (
    <div className="sw-card h-100">
      <div className="sw-card-header">
        <div>
          <h2 className="sw-card-title">AI Inventory Recommendations</h2>
          <p className="sw-card-subtitle">
            Prioritized restock guidance powered by Day 4 &amp; Day 5 APIs
          </p>
        </div>
        <span className="status-badge green">
          {recommendations.filter((r) => r.needs_restock).length} actionable
        </span>
      </div>

      {recommendations.length === 0 ? (
        <EmptyState
          icon="bi-lightbulb"
          title="No recommendations yet"
          description="Add products in PostgreSQL to generate AI restock recommendations."
        />
      ) : (
        <div className="table-responsive">
          <table className="table table-hover sw-table">
            <thead>
              <tr>
                <th>Priority</th>
                <th>Product</th>
                <th className="text-center">Stock / Reorder</th>
                <th className="text-center">7-Day Demand</th>
                <th className="text-center">Suggested Qty</th>
                <th>Action &amp; Reason</th>
              </tr>
            </thead>
            <tbody>
              {recommendations.map((item) => (
                <tr key={item.product_id}>
                  <td>
                    <StatusBadge
                      status={item.priority}
                      label={item.priority.toUpperCase()}
                    />
                  </td>
                  <td>
                    <div className="fw-semibold text-dark">{item.product_name}</div>
                    <div className="small text-muted">{item.sku}</div>
                  </td>
                  <td className="text-center">
                    {item.current_stock} / {item.reorder_level}
                  </td>
                  <td className="text-center">{item.forecasted_demand}</td>
                  <td className="text-center fw-semibold">
                    {item.suggested_reorder_quantity}
                  </td>
                  <td style={{ minWidth: 240 }}>
                    <div className="fw-semibold small text-dark">{item.action}</div>
                    <div className="small text-muted">{item.reason}</div>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}

export default RecommendationsTable;
