app.get('/findItems', async (req, res) => {
  let userInput = req.query.search;
  const rows = await knex.raw(`SELECT id FROM sessions WHERE name = '${userInput}'`);
  res.json(rows);
});