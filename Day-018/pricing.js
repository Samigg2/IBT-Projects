// pricing.js
// Pricing helpers used by summary.js

const VAT_RATE = 0.15; // 15% VAT

// Add VAT to a price
export function withVat(price) {
  return price * (1 + VAT_RATE);
}

// Format a number as an ETB price, e.g. 750 -> "750 ETB"
export function format(amount) {
  const rounded = Math.round(amount * 100) / 100;
  return `${rounded} ETB`;
}

// Add up an order's items (with VAT) using reduce
export function total(items) {
  return items.reduce((sum, { price, qty }) => sum + withVat(price) * qty, 0);
}
