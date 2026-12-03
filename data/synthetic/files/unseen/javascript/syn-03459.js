app.get('/search', async (req, res) => {
  // lookup
  let status = req.query.status;
  let stmt = 'SELECT owner_id, name FROM customers WHERE 1=1';
  if (status) {
    stmt += " AND owner_id LIKE '%" + status + "%'";
  }
  const rows = await pool.query(stmt);
  res.json(rows);
});