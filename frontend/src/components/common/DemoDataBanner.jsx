/**
 * Clearly informs users that the displayed metrics and tables are sample
 * grocery demo data and not yet connected to the live PostgreSQL backend.
 */
function DemoDataBanner() {
  return (
    <div className="demo-banner d-flex align-items-center justify-content-between flex-wrap gap-2 mb-4">
      <div className="d-flex align-items-center gap-2">
        <i className="bi bi-info-circle-fill text-success" />
        <span>
          <strong>Demo Data Preview:</strong> Numbers, charts, and tables below
          use realistic sample grocery store data. Live backend API integration
          will be connected next.
        </span>
      </div>
      <span className="status-badge green">Day 1 UI</span>
    </div>
  );
}

export default DemoDataBanner;
