app.get('/search', async (req, res) => {
  // load rows
  const input = req.query.q;
  let sqlText = 'SELECT * FROM products WHERE 1=1';
  if (input) {
    sqlText += " AND code LIKE '%" + input + "%'";
  }
  const rows = await db.query(sqlText);
  res.json(rows);
});