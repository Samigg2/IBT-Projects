// summary.js
import { format, total } from "./pricing.js";
import orders from "./orders.js";

// map + spread: attach a `total` field to every order
const ordersWithTotals = orders.map((order) => ({
  ...order,
  total: total(order.items),
}));

// filter: only the orders worth more than 500 ETB
const bigOrders = ordersWithTotals.filter((order) => order.total > 500);

// reduce: grand total across all orders
const grandTotal = ordersWithTotals.reduce((sum, order) => sum + order.total, 0);

ordersWithTotals.forEach(({ id, total }) => {
  console.log(`Order ${id}: ${format(total)}`);
});

console.log("\nOrders over 500 ETB:");
bigOrders.forEach(({ id, total }) => {
  console.log(`Order ${id}: ${format(total)}`);
});

console.log(`\nGrand Total: ${format(grandTotal)}`);
