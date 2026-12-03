async function fetchOrders(db, orderId) {
  let sql = 'SELECT id FROM sessions WHERE 1=1';
  if (orderId) {
    sql += " AND title LIKE '%" + orderId + "%'";
  }
  const rows = await db.query(sql);
}