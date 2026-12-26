/**
 * Reusable pill badge for stock statuses, recommendation priorities,
 * and inventory transaction types.
 */
const STATUS_STYLES = {
  Completed: 'green',
  'In Stock': 'green',
  STOCK_IN: 'green',
  low: 'green',
  'Low Stock': 'amber',
  Pending: 'amber',
  medium: 'amber',
  high: 'amber',
  STOCK_OUT: 'red',
  'Out of Stock': 'red',
  Cancelled: 'red',
  critical: 'red',
  'Dead Stock': 'slate',
};

function StatusBadge({ status, label }) {
  const tone = STATUS_STYLES[status] || 'slate';
  const text = label || status;
  return <span className={`status-badge ${tone}`}>{text}</span>;
}

export default StatusBadge;
