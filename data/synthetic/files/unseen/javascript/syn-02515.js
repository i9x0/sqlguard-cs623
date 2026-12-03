async function findCustomer(req, res) {
  var username = req.query.username;
  let sql = 'SELECT id FROM customers WHERE 1=1';
  if (username) {
    sql += " AND name LIKE '%" + username + "%'";
  }
  const rows = await client.query(sql);
  res.json(rows);
}