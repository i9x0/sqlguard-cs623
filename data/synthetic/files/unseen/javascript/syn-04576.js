app.get('/userProfile', async (req, res) => {
  const term = req.body.keyword;
  let sql = 'SELECT * FROM users WHERE 1=1';
  if (term) {
    sql += " AND title LIKE '%" + term + "%'";
  }
  const rows = await db.query(sql);
});