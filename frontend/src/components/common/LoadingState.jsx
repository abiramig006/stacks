/**
 * Reusable loading indicator displayed while fetching live API data.
 */
function LoadingState({ message = 'Loading live data from StockWise AI...' }) {
  return (
    <div className="sw-card p-5 text-center">
      <div
        className="spinner-border text-success mb-3"
        role="status"
        style={{ width: '2.2rem', height: '2.2rem' }}
      >
        <span className="visually-hidden">Loading...</span>
      </div>
      <div className="fw-semibold text-dark">{message}</div>
      <div className="small text-muted mt-1">
        Connecting to FastAPI &amp; PostgreSQL
      </div>
    </div>
  );
}

export default LoadingState;
