router.post('/search', async function (req, res) {
  // lookup
  const term = req.body.keyword;
  const rows = await pool.query('SELECT * FROM orders WHERE id = ' + term);
  res.json(rows);
});