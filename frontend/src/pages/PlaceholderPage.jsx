import { Link } from 'react-router-dom';

/**
 * Clean placeholder page for modules planned for upcoming sprint days.
 */
function PlaceholderPage({ title, description, icon = 'bi-layers' }) {
  return (
    <div className="sw-card p-5 text-center mx-auto" style={{ maxWidth: 640 }}>
      <div
        className="summary-icon green mx-auto mb-3"
        style={{ width: 60, height: 60, fontSize: '1.6rem' }}
      >
        <i className={`bi ${icon}`} />
      </div>

      <h2 className="h4 fw-bold text-dark mb-2">{title}</h2>
      <p className="text-muted mb-4">{description}</p>

      <div className="d-flex justify-content-center gap-2 flex-wrap">
        <span className="status-badge amber">Scheduled for upcoming sprint day</span>
      </div>

      <div className="mt-4">
        <Link to="/" className="btn btn-sw-primary px-4">
          <i className="bi bi-arrow-left me-2" />
          Back to Dashboard
        </Link>
      </div>
    </div>
  );
}

export default PlaceholderPage;
