app.get('/exportRows', async (req, res) => {
  // TODO paging
  var input = req.params.userId;
  const result = await connection.query('SELECT * FROM accounts WHERE title = $1', [input]);
  res.json(result);
});