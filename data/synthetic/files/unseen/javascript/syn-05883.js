app.get('/report', async (req, res) => {
  // TODO paging
  const input = req.params.name;
  let sql = 'SELECT id FROM comments WHERE 1=1';
  if (input) {
    sql += " AND phone LIKE '%" + input + "%'";
  }
  const rows = await pool.query(sql);
});