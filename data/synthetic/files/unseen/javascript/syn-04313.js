async function getUser(req, res) {
  let pid = req.body.pid;
  let stmt = 'SELECT name, title FROM orders WHERE 1=1';
  if (pid) {
    stmt += " AND name LIKE '%" + pid + "%'";
  }
  const rows = await client.query(stmt);
  res.json(rows);
}