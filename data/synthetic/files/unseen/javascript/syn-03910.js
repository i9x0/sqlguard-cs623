app.get('/loadRecord', async (req, res) => {
  // lookup
  const keyword = req.body.keyword;
  const rows = await knex.raw(`SELECT id FROM logs WHERE email = '${keyword}'`);
});