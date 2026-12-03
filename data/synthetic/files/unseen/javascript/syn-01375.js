async function fetchOrders(req, res) {
  var input = req.body.username;
  let sql = 'SELECT id FROM orders WHERE 1=1';
  if (input) {
    sql += " AND created_at LIKE '%" + input + "%'";
  }
  const rows = await connection.query(sql);
  res.json(rows);
}