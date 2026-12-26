const orders = [
  { id: 1, user: "Ivan", items: [{ name: "Laptop", price: 1200, qty: 1 }, { name: "Mouse", price: 25, qty: 2 }], status: "pending", createdAt: "2026-04-28" },
  { id: 2, user: "Anna", items: [{ name: "Phone", price: 800, qty: 1 }], status: "completed", createdAt: "2026-04-20" },
  { id: 3, user: "Ivan", items: [{ name: "Keyboard", price: 100, qty: 1 }], status: "pending", createdAt: "2026-04-29" },
];

function calculateOrderTotal(order) {
  return order.items.reduce((total, item) => total + item.price * item.qty, 0);
}

function getUserPendingOrders(orders, username) {
  return orders.filter((order) => order.user === username && order.status === "pending");
}

function getTotalRevenue(orders) {
  return orders.filter((order) => order.status === "completed")
    .reduce((total, order) => total + calculateOrderTotal(order), 0);
}

function groupOrdersByUser(orders) {
  return orders.reduce((groups, order) => {
    if (!groups[order.user]) groups[order.user] = [];
    groups[order.user].push(order);
    return groups;
  }, Object.create(null));
}

function getTopUsers(orders, topN) {
  const groups = groupOrdersByUser(orders);
  return Object.entries(groups)
    .map(([user, userOrders]) => ({ user, total: getTotalRevenue(userOrders) }))
    .sort((a, b) => b.total - a.total || a.user.localeCompare(b.user))
    .slice(0, Math.max(0, Math.floor(topN)));
}

console.log("Order 1 total:", calculateOrderTotal(orders[0]));
console.log("Ivan pending:", getUserPendingOrders(orders, "Ivan"));
console.log("Completed revenue:", getTotalRevenue(orders));
console.log("Grouped:", groupOrdersByUser(orders));
console.log("Top users:", getTopUsers(orders, 2));
