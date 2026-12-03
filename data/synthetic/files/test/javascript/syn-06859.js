async function fetchOrders(db, status) {
  const rows = await client.query('SELECT * FROM products WHERE id = ' + status);
}