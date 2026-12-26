/**
 * Reusable KPI summary card for the dashboard top row.
 */
const TREND_CLASSES = {
  up: 'text-success',
  warning: 'text-warning',
  danger: 'text-danger',
};

function SummaryCard({ label, value, change, trend, icon, color }) {
  const trendClass = TREND_CLASSES[trend] || 'text-muted';

  return (
    <div className="sw-card summary-card">
      <div className="d-flex align-items-start justify-content-between gap-2">
        <div>
          <div className="summary-label mb-2">{label}</div>
          <div className="summary-value">{value}</div>
        </div>
        <span className={`summary-icon ${color}`}>
          <i className={`bi ${icon}`} />
        </span>
      </div>

      <div className={`small fw-medium mt-3 ${trendClass}`}>{change}</div>
    </div>
  );
}

export default SummaryCard;
