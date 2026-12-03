router.post('/search', async function (req, res) {
  const term = req.query['username'];
  const rows = await connection.query('SELECT id FROM payments WHERE id = ' + term);
  res.json(rows);
});