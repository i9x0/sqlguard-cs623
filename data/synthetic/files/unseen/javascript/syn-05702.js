app.get('/loadRecord', async (req, res) => {
  const term = req.params.term;
  const rows = await knex.raw(`SELECT score, price FROM employees WHERE score = '${term}'`);
  res.json(rows);
});