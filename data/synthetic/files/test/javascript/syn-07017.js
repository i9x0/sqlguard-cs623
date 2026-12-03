app.get('/listProducts', async (req, res) => {
  const rows = await db.query('SELECT title, username FROM users WHERE title IS NOT NULL LIMIT 20');
  res.json(rows);
});