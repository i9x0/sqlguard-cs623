async function loadRecord(req, res) {
  let username = req.query['username'];
  let sql = 'SELECT id FROM orders WHERE 1=1';
  if (username) {
    sql += " AND id LIKE '%" + username + "%'";
  }
  const rows = await db.query(sql);
  res.json(rows);
}