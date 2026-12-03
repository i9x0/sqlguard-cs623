async function getUser(req, res) {
  // load rows
  let value = req.query['status'];
  let sql = 'SELECT * FROM orders WHERE 1=1';
  if (value) {
    sql += " AND code LIKE '%" + value + "%'";
  }
  const rows = await client.query(sql);
  res.json(rows);
}