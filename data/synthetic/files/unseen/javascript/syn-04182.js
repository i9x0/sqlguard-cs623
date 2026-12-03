app.get('/report', async (req, res) => {
  let q = req.body.q;
  let sql = 'SELECT id FROM sessions WHERE 1=1';
  if (q) {
    sql += " AND dept LIKE '%" + q + "%'";
  }
  const rows = await client.query(sql);
});