import { NavLink } from 'react-router-dom';

/**
 * All navigation items for the StockWise AI grocery inventory platform.
 * Keeping them in a single array makes the sidebar easy to maintain.
 */
export const NAV_ITEMS = [
  { label: 'Dashboard', path: '/', icon: 'bi-grid-1x2', section: 'Overview' },
  { label: 'Products', path: '/products', icon: 'bi-basket2', section: 'Operations' },
  { label: 'Inventory', path: '/inventory', icon: 'bi-boxes', section: 'Operations' },
  { label: 'Sales', path: '/sales', icon: 'bi-receipt', section: 'Operations' },
  { label: 'Suppliers', path: '/suppliers', icon: 'bi-truck', section: 'Operations' },
  { label: 'Purchases', path: '/purchases', icon: 'bi-cart-plus', section: 'Operations' },
  {
    label: 'Demand Forecast',
    path: '/demand-forecast',
    icon: 'bi-graph-up-arrow',
    section: 'Intelligence',
  },
  {
    label: 'Stockout Alerts',
    path: '/stockout-alerts',
    icon: 'bi-bell',
    section: 'Intelligence',
  },
  {
    label: 'Dead Stock',
    path: '/dead-stock',
    icon: 'bi-archive',
    section: 'Intelligence',
  },
  {
    label: 'Reports',
    path: '/reports',
    icon: 'bi-file-earmark-bar-graph',
    section: 'Intelligence',
  },
];

const SECTIONS = ['Overview', 'Operations', 'Intelligence'];

function Sidebar({ isOpen, onClose }) {
  return (
    <>
      {/* Dark backdrop shown only on mobile when the drawer is open */}
      {isOpen && (
        <div
          className="sidebar-backdrop d-lg-none"
          onClick={onClose}
          aria-hidden="true"
        />
      )}

      <aside
        className={`app-sidebar ${isOpen ? 'open' : ''}`}
        aria-label="Primary navigation"
      >
        {/* Brand header */}
        <div className="sidebar-brand">
          <div className="d-flex align-items-center gap-2">
            <span className="brand-mark">
              <i className="bi bi-leaf" />
            </span>
            <div>
              <div className="brand-title">StockWise AI</div>
              <div className="brand-subtitle">Grocery Inventory</div>
            </div>
          </div>

          <button
            type="button"
            className="btn btn-sm btn-light d-lg-none"
            onClick={onClose}
            aria-label="Close navigation menu"
          >
            <i className="bi bi-x-lg" />
          </button>
        </div>

        {/* Navigation links grouped by section */}
        <nav className="sidebar-nav">
          {SECTIONS.map((section) => (
            <div key={section} className="mb-2">
              <div className="sidebar-section-label">{section}</div>
              {NAV_ITEMS.filter((item) => item.section === section).map((item) => (
                <NavLink
                  key={item.path}
                  to={item.path}
                  end={item.path === '/'}
                  onClick={onClose}
                  className={({ isActive }) =>
                    `sidebar-link ${isActive ? 'active' : ''}`
                  }
                >
                  <i className={`bi ${item.icon}`} />
                  <span>{item.label}</span>
                </NavLink>
              ))}
            </div>
          ))}
        </nav>

        {/* Footer note */}
        <div className="sidebar-footer">
          <div className="fw-semibold text-dark">Day 1 Foundation</div>
          <div>Smart Demand &amp; Stock Control</div>
        </div>
      </aside>
    </>
  );
}

export default Sidebar;
