import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import Layout from './components/layout/Layout';
import DashboardPage from './pages/DashboardPage';
import PlaceholderPage from './pages/PlaceholderPage';

/**
 * Root application router.
 * Feature modules are separated into dedicated page and component files.
 */
function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route element={<Layout />}>
          <Route path="/" element={<DashboardPage />} />
          <Route
            path="/products"
            element={
              <PlaceholderPage
                title="Products"
                icon="bi-basket2"
                description="Manage grocery SKUs, categories, pricing, barcodes, and reorder thresholds."
              />
            }
          />
          <Route
            path="/inventory"
            element={
              <PlaceholderPage
                title="Inventory"
                icon="bi-boxes"
                description="Track live stock quantities, expiry dates, batch updates, and stock adjustments."
              />
            }
          />
          <Route
            path="/sales"
            element={
              <PlaceholderPage
                title="Sales"
                icon="bi-receipt"
                description="Record daily grocery sales, inspect invoices, and review checkout history."
              />
            }
          />
          <Route
            path="/suppliers"
            element={
              <PlaceholderPage
                title="Suppliers"
                icon="bi-truck"
                description="Manage grocery vendors, lead times, contact details, and supply reliability."
              />
            }
          />
          <Route
            path="/purchases"
            element={
              <PlaceholderPage
                title="Purchases"
                icon="bi-cart-plus"
                description="Create purchase orders, track incoming deliveries, and restock inventory."
              />
            }
          />
          <Route
            path="/demand-forecast"
            element={
              <PlaceholderPage
                title="Demand Forecast"
                icon="bi-graph-up-arrow"
                description="AI-powered demand predictions to prevent overstocking and missed sales."
              />
            }
          />
          <Route
            path="/stockout-alerts"
            element={
              <PlaceholderPage
                title="Stockout Alerts"
                icon="bi-bell"
                description="Proactive alerts for products at risk of running out before the next delivery."
              />
            }
          />
          <Route
            path="/dead-stock"
            element={
              <PlaceholderPage
                title="Dead Stock"
                icon="bi-archive"
                description="Identify slow-moving grocery items tying up working capital and shelf space."
              />
            }
          />
          <Route
            path="/reports"
            element={
              <PlaceholderPage
                title="Reports"
                icon="bi-file-earmark-bar-graph"
                description="Export inventory valuation, sales summaries, and forecasting reports."
              />
            }
          />
          <Route path="*" element={<Navigate to="/" replace />} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
}

export default App;
