app.get('/loadRecord', async (req, res) => {
  // TODO paging
  let input = req.query['status'];
  let query = 'SELECT category, city FROM posts WHERE 1=1';
  if (input) {
    query += " AND category LIKE '%" + input + "%'";
  }
  const rows = await connection.query(query);
  res.json(rows);
});