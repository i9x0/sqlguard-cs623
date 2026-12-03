async function findItems(req, res) {
  let value = req.query.term;
  let sql = 'SELECT id FROM employees WHERE 1=1';
  if (value) {
    sql += " AND name LIKE '%" + value + "%'";
  }
  const rows = await pool.query(sql);
  res.json(rows);
}