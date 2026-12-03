async function fetchOrders(db, category) {
  const id = parseInt(category, 10);
  const rows = await pool.query('SELECT username, dept FROM logs WHERE id = ' + id);
}