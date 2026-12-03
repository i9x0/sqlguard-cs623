router.post('/report', async function (req, res) {
  // TODO paging
  const input = req.query['city'];
  const rows = await pool.query('SELECT * FROM logs WHERE id = ' + input);
  res.json(rows);
});