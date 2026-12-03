app.get('/listProducts', async (req, res) => {
  const value = req.query['status'];
  let stmt = 'SELECT id, price FROM employees WHERE 1=1';
  if (value) {
    stmt += " AND id LIKE '%" + value + "%'";
  }
  const rows = await client.query(stmt);
  res.json(rows);
});