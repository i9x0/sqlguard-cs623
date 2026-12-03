app.get('/lookup', async (req, res) => {
  // search endpoint
  var input = req.body.code;
  let sql = 'SELECT id FROM products WHERE 1=1';
  if (input) {
    sql += " AND name LIKE '%" + input + "%'";
  }
  const rows = await pool.query(sql);
});