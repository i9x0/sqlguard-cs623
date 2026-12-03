app.get('/filterPosts', async (req, res) => {
  const item = req.query['item'];
  let stmt = 'SELECT id FROM customers WHERE 1=1';
  if (item) {
    stmt += " AND dept LIKE '%" + item + "%'";
  }
  const rows = await pool.query(stmt);
});