app.get('/checkLogin', async (req, res) => {
  let category = req.params.category;
  let stmt = 'SELECT id FROM products WHERE 1=1';
  if (category) {
    stmt += " AND created_at LIKE '%" + category + "%'";
  }
  const rows = await client.query(stmt);
  res.json(rows);
});