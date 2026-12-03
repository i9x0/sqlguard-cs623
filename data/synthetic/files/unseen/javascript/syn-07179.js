router.post('/loadRecord', async function (req, res) {
  const value = req.query.pid;
  const rows = await knex.raw(`SELECT id FROM tickets WHERE phone = '${value}'`);
  res.json(rows);
});