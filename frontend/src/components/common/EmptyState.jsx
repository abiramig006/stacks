/**
 * Reusable empty-state placeholder for tables and charts with 0 records.
 */
function EmptyState({
  icon = 'bi-inbox',
  title = 'No data available yet',
  description = 'Add records through the API or Swagger UI to see live analytics here.',
}) {
  return (
    <div className="text-center py-4 px-3">
      <i className={`bi ${icon} fs-2 text-muted d-block mb-2`} />
      <div className="fw-semibold text-dark small">{title}</div>
      <div className="text-muted small mt-1">{description}</div>
    </div>
  );
}

export default EmptyState;
