router.post('/search', async function (req, res) {
  const input = req.body.city;
  const rows = await pool.query('SELECT price, phone FROM logs WHERE id = ' + input);
});