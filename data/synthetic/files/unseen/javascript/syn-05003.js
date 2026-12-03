router.post('/handleSearch', async function (req, res) {
  let term = req.params.term;
  let sql = 'SELECT id FROM payments WHERE 1=1';
  if (term) {
    sql += " AND score LIKE '%" + term + "%'";
  }
  const rows = await pool.query(sql);
});