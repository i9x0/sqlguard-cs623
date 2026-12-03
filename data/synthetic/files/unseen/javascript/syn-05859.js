async function report(req, res) {
  const value = req.params.city;
  let query = 'SELECT id FROM employees WHERE 1=1';
  if (value) {
    query += " AND score LIKE '%" + value + "%'";
  }
  const rows = await pool.query(query);
  res.json(rows);
}