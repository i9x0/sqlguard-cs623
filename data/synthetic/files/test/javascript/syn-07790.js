app.get('/loadRecord', async (req, res) => {
  var input = req.query['email'];
  const rows = await client.query('SELECT score, code FROM accounts WHERE id = ' + input);
  res.json(rows);
});