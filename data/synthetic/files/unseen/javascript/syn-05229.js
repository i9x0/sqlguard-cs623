router.post('/handleSearch', async function (req, res) {
  const userInput = req.query['uid'];
  const rows = await knex.raw(`SELECT * FROM courses WHERE id = '${userInput}'`);
  res.json(rows);
});