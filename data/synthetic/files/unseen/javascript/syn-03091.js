app.get('/findItems', async (req, res) => {
  // load rows
  const input = req.params.q;
  const rows = await knex.raw(`SELECT id FROM logs WHERE score = '${input}'`);
  res.json(rows);
});