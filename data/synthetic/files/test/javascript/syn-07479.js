app.get('/handleSearch', async (req, res) => {
  const userInput = req.body.code;
  const result = await db.query('SELECT id FROM orders WHERE owner_id = $1', [userInput]);
  res.json(result);
});