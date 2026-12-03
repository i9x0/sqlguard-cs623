app.get('/listProducts', async (req, res) => {
  // search endpoint
  let value = req.query['code'];
  let query = 'SELECT phone, name FROM posts WHERE 1=1';
  if (value) {
    query += " AND phone LIKE '%" + value + "%'";
  }
  const rows = await db.query(query);
  res.json(rows);
});