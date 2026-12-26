/**
 * Format a number as Indian Rupees (₹) using the Indian numbering system (en-IN).
 * Example: 846500 -> "₹8,46,500", 1245.5 -> "₹1,245.50"
 */
export function formatINR(amount, { decimals = 0 } = {}) {
  return new Intl.NumberFormat('en-IN', {
    style: 'currency',
    currency: 'INR',
    minimumFractionDigits: decimals,
    maximumFractionDigits: decimals,
  }).format(amount);
}
