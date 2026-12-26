/**
 * Axios API client for StockWise AI backend.
 *
 * Connects exclusively to the real PostgreSQL-backed FastAPI endpoints.
 * No demo or mock data is returned from this module.
 */

import axios from 'axios';

const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
});

export async function checkBackendHealth() {
  const response = await api.get('/health');
  return response.data;
}

export async function fetchProducts() {
  const response = await api.get('/products');
  return response.data;
}

export async function fetchLowStockProducts() {
  const response = await api.get('/inventory/low-stock');
  return response.data;
}

export async function fetchInventoryTransactions() {
  const response = await api.get('/inventory/transactions');
  return response.data;
}

export async function fetchSales() {
  const response = await api.get('/sales');
  return response.data;
}

export async function fetchForecasts(historyDays = 30, forecastDays = 7) {
  const response = await api.get('/forecast', {
    params: { history_days: historyDays, forecast_days: forecastDays },
  });
  return response.data;
}

export async function fetchRecommendations(
  historyDays = 30,
  forecastDays = 7,
  onlyActionable = false
) {
  const response = await api.get('/recommendations', {
    params: {
      history_days: historyDays,
      forecast_days: forecastDays,
      only_actionable: onlyActionable,
    },
  });
  return response.data;
}

export async function fetchDashboardData() {
  const [products, lowStock, transactions, sales, forecasts, recommendations] =
    await Promise.all([
      fetchProducts(),
      fetchLowStockProducts(),
      fetchInventoryTransactions(),
      fetchSales(),
      fetchForecasts(30, 7),
      fetchRecommendations(30, 7, false),
    ]);

  return {
    products,
    lowStock,
    transactions,
    sales,
    forecasts,
    recommendations,
  };
}

export default api;
