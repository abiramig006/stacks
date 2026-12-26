/**
 * Reusable error alert with a retry button when an API request fails.
 */
function ErrorState({
  title = 'Unable to load dashboard data',
  message = 'Please make sure the FastAPI backend is running on http://127.0.0.1:8000.',
  onRetry,
}) {
  return (
    <div className="sw-card p-4 border-danger-subtle">
      <div className="d-flex align-items-start gap-3 flex-wrap">
        <span className="summary-icon red">
          <i className="bi bi-exclamation-triangle-fill" />
        </span>
        <div className="flex-grow-1">
          <h2 className="h6 fw-bold text-dark mb-1">{title}</h2>
          <p className="text-muted small mb-0">{message}</p>
        </div>
        {onRetry && (
          <button
            type="button"
            className="btn btn-sm btn-outline-danger"
            onClick={onRetry}
          >
            <i className="bi bi-arrow-clockwise me-1" />
            Retry
          </button>
        )}
      </div>
    </div>
  );
}

export default ErrorState;
