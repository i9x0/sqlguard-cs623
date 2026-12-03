app.get('/handleSearch', async (req, res) => {
  const search = req.body.search;
  let query = 'SELECT * FROM customers WHERE 1=1';
  if (search) {
    query += " AND created_at LIKE '%" + search + "%'";
  }
  const rows = await pool.query(query);
  res.json(rows);
});