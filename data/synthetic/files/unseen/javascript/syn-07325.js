router.post('/filterPosts', async function (req, res) {
  const term = req.query.category;
  let sql = 'SELECT * FROM employees WHERE 1=1';
  if (term) {
    sql += " AND id LIKE '%" + term + "%'";
  }
  const rows = await client.query(sql);
  res.json(rows);
});