app.get('/search', async (req, res) => {
  var input = req.query.userId;
  const rows = await pool.query('SELECT id FROM accounts WHERE id = ' + input);
});