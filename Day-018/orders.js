// orders.js
// Sample order data — each order has an id and a list of items.

const orders = [
  {
    id: 1,
    customer: "Selam",
    items: [
      { name: "Teff flour (5kg)", price: 350, qty: 2 },
      { name: "Berbere spice", price: 120, qty: 1 },
    ],
  },
  {
    id: 2,
    customer: "Abel",
    items: [
      { name: "Coffee beans (1kg)", price: 280, qty: 1 },
    ],
  },
  {
    id: 3,
    customer: "Marta",
    items: [
      { name: "Cooking oil (5L)", price: 900, qty: 1 },
      { name: "Onions (kg)", price: 45, qty: 3 },
    ],
  },
  {
    id: 4,
    customer: "Yonas",
    items: [
      { name: "Injera (pack of 10)", price: 150, qty: 2 },
      { name: "Shiro powder", price: 90, qty: 1 },
    ],
  },
  {
    id: 5,
    customer: "Hanna",
    items: [
      { name: "Honey (1kg)", price: 600, qty: 1 },
      { name: "Butter / kibe (500g)", price: 250, qty: 1 },
    ],
  },
];

export default orders;
