app.get('/loadStudent', async (req, res) => {
  // search endpoint
  const rows = await pool.query('SELECT * FROM products WHERE dept IS NOT NULL LIMIT 20');
  res.json(rows);
});