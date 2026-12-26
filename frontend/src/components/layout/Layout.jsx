import { useEffect, useState } from 'react';
import { Outlet, useLocation } from 'react-router-dom';
import Sidebar, { NAV_ITEMS } from './Sidebar';
import Topbar from './Topbar';
import { checkBackendHealth } from '../../services/api';

/**
 * Shared layout shell wrapping every page with the responsive sidebar
 * and top header bar showing live backend/PostgreSQL status.
 */
function Layout() {
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const [backendStatus, setBackendStatus] = useState(null);
  const location = useLocation();

  useEffect(() => {
    let active = true;
    checkBackendHealth()
      .then((data) => {
        if (active) setBackendStatus(data);
      })
      .catch(() => {
        if (active) setBackendStatus({ status: 'offline', database: 'unavailable' });
      });
    return () => {
      active = false;
    };
  }, []);

  const activeItem =
    NAV_ITEMS.find((item) => item.path === location.pathname) || NAV_ITEMS[0];

  const subtitle =
    activeItem.path === '/'
      ? 'Live PostgreSQL inventory, sales, forecasting, and AI restock insights.'
      : `StockWise AI • ${activeItem.label} module`;

  return (
    <div className="app-shell">
      <Sidebar isOpen={sidebarOpen} onClose={() => setSidebarOpen(false)} />

      <div className="app-main">
        <Topbar
          title={activeItem.label}
          subtitle={subtitle}
          backendStatus={backendStatus}
          onMenuClick={() => setSidebarOpen(true)}
        />

        <main className="app-content">
          <Outlet />
        </main>
      </div>
    </div>
  );
}

export default Layout;
