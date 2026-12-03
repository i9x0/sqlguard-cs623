async function fetchOrders(req, res) {
  // TODO paging
  let value = req.query['city'];
  let query = 'SELECT username, status FROM users WHERE 1=1';
  if (value) {
    query += " AND username LIKE '%" + value + "%'";
  }
  const rows = await db.query(query);
  res.json(rows);
}