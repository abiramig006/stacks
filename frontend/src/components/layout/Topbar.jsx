function Topbar({ title, subtitle, onMenuClick, backendStatus }) {
  const isConnected = backendStatus?.database === 'connected';
  const isChecking = backendStatus === null;

  let pillClass = 'bg-danger-subtle text-danger border border-danger-subtle';
  let pillIcon = 'bi-wifi-off';
  let pillText = 'API Offline';

  if (isChecking) {
    pillClass = 'bg-light text-muted border';
    pillIcon = 'bi-arrow-repeat';
    pillText = 'Checking API...';
  } else if (isConnected) {
    pillClass = 'demo-pill';
    pillIcon = 'bi-database-check';
    pillText = 'Live PostgreSQL';
  } else if (backendStatus?.status === 'ok') {
    pillClass = 'bg-warning-subtle text-warning-emphasis border border-warning-subtle';
    pillIcon = 'bi-exclamation-circle';
    pillText = 'DB Unavailable';
  }

  return (
    <header className="app-topbar">
      <div className="d-flex align-items-center gap-3">
        <button
          type="button"
          className="btn btn-outline-secondary btn-sm d-lg-none"
          onClick={onMenuClick}
          aria-label="Open navigation menu"
        >
          <i className="bi bi-list fs-5" />
        </button>

        <div>
          <h1 className="topbar-title">{title}</h1>
          {subtitle && <p className="topbar-subtitle">{subtitle}</p>}
        </div>
      </div>

      <div className="d-flex align-items-center gap-2">
        <span
          className={`${pillClass} rounded-pill px-3 py-1 small fw-semibold d-inline-flex align-items-center gap-1`}
          style={{ whiteSpace: 'nowrap' }}
          title={backendStatus?.database_message || 'Backend connection status'}
        >
          <i className={`bi ${pillIcon}`} />
          {pillText}
        </span>
      </div>
    </header>
  );
}

export default Topbar;
