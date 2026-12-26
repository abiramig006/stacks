/**
 * DEMO DATA — StockWise AI
 * ---------------------------------------------------------------------------
 * All values in this file are realistic SAMPLE / DEMO grocery store data
 * created for Day 1 UI development and preview.
 *
 * They are NOT fetched from the database yet. In upcoming sprint days,
 * these will be replaced by real Axios API calls to the FastAPI backend.
 */

export const IS_DEMO_DATA = true;

export const demoSummaryCards = [
  {
    id: 'total-products',
    label: 'Total Products',
    value: '1,248',
    change: '+24 this week',
    trend: 'up',
    icon: 'bi-box-seam',
    color: 'green',
  },
  {
    id: 'total-stock-value',
    label: 'Total Stock Value',
    value: '₹8,46,500',
    change: '+6.2% vs last month',
    trend: 'up',
    icon: 'bi-currency-rupee',
    color: 'navy',
  },
  {
    id: 'low-stock-items',
    label: 'Low Stock Items',
    value: '34',
    change: 'Reorder recommended',
    trend: 'warning',
    icon: 'bi-exclamation-triangle',
    color: 'amber',
  },
  {
    id: 'out-of-stock-items',
    label: 'Out of Stock Items',
    value: '9',
    change: 'Action needed today',
    trend: 'danger',
    icon: 'bi-x-octagon',
    color: 'red',
  },
];

// Weekly sales overview for the Recharts Area/Bar chart (Demo Data, in ₹)
export const demoSalesOverview = [
  { day: 'Mon', sales: 42500, orders: 142 },
  { day: 'Tue', sales: 38900, orders: 128 },
  { day: 'Wed', sales: 46800, orders: 159 },
  { day: 'Thu', sales: 51200, orders: 174 },
  { day: 'Fri', sales: 64300, orders: 215 },
  { day: 'Sat', sales: 118500, orders: 268 },
  { day: 'Sun', sales: 109100, orders: 231 },
];

// Inventory stock health breakdown for the Recharts Donut chart (Demo Data)
export const demoStockStatus = [
  { name: 'In Stock', value: 1126, color: '#16a34a' },
  { name: 'Low Stock', value: 34, color: '#d97706' },
  { name: 'Out of Stock', value: 9, color: '#dc2626' },
  { name: 'Dead Stock', value: 79, color: '#64748b' },
];

// Recent checkout transactions (Demo Data)
export const demoRecentSales = [
  {
    id: 'INV-1048',
    date: 'Dec 26, 10:42 AM',
    customer: 'Ananya Sharma',
    items: 14,
    payment: 'UPI',
    total: 2480.5,
    status: 'Completed',
  },
  {
    id: 'INV-1047',
    date: 'Dec 26, 10:15 AM',
    customer: 'Rohan Nair',
    items: 7,
    payment: 'UPI',
    total: 1245.0,
    status: 'Completed',
  },
  {
    id: 'INV-1046',
    date: 'Dec 26, 09:58 AM',
    customer: 'Priya Deshmukh',
    items: 22,
    payment: 'Card',
    total: 4680.75,
    status: 'Completed',
  },
  {
    id: 'INV-1045',
    date: 'Dec 26, 09:31 AM',
    customer: 'Karthik Reddy',
    items: 5,
    payment: 'Cash',
    total: 635.0,
    status: 'Completed',
  },
  {
    id: 'INV-1044',
    date: 'Dec 26, 09:05 AM',
    customer: 'Meera Iyer',
    items: 9,
    payment: 'UPI',
    total: 1890.25,
    status: 'Pending',
  },
];

// Low stock and out-of-stock products needing attention (Demo Data)
export const demoLowStockProducts = [
  {
    sku: 'GRC-1012',
    name: 'Basmati Rice (5 kg)',
    category: 'Grains & Staples',
    currentStock: 0,
    reorderLevel: 20,
    supplier: 'Shree Grain Mills',
    status: 'Out of Stock',
  },
  {
    sku: 'GRC-2045',
    name: 'Full Cream Milk (1 L)',
    category: 'Dairy',
    currentStock: 6,
    reorderLevel: 30,
    supplier: 'Nandini Dairy Co.',
    status: 'Low Stock',
  },
  {
    sku: 'GRC-3081',
    name: 'Whole Wheat Flour (Atta, 10 kg)',
    category: 'Grains & Staples',
    currentStock: 4,
    reorderLevel: 18,
    supplier: 'Annapurna Agro Foods',
    status: 'Low Stock',
  },
  {
    sku: 'GRC-4110',
    name: 'Refined Sugar (1 kg)',
    category: 'Essentials',
    currentStock: 0,
    reorderLevel: 25,
    supplier: 'Kaveri Sugar Traders',
    status: 'Out of Stock',
  },
  {
    sku: 'GRC-5023',
    name: 'Farm Eggs (Tray of 30)',
    category: 'Dairy & Poultry',
    currentStock: 5,
    reorderLevel: 20,
    supplier: 'Venkateswara Poultry',
    status: 'Low Stock',
  },
  {
    sku: 'GRC-6014',
    name: 'Sunflower Cooking Oil (1 L)',
    category: 'Cooking Oils',
    currentStock: 7,
    reorderLevel: 24,
    supplier: 'Surya Oil Distributors',
    status: 'Low Stock',
  },
];
