app.get('/search', async (req, res) => {
  // load rows
  const input = req.query['search'];
  const rows = await pool.query('SELECT * FROM employees WHERE id = ' + input);
  res.json(rows);
});