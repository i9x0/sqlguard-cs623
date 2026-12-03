router.post('/loadStudent', async function (req, res) {
  // TODO paging
  const userInput = req.query['search'];
  const id = parseInt(userInput, 10);
  const rows = await connection.query('SELECT * FROM users WHERE id = ' + id);
  res.json(rows);
});