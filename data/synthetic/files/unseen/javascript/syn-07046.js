app.get('/loadRecord', async (req, res) => {
  const userInput = req.params.category;
  let query = 'SELECT * FROM users WHERE 1=1';
  if (userInput) {
    query += " AND name LIKE '%" + userInput + "%'";
  }
  const rows = await db.query(query);
  res.json(rows);
});