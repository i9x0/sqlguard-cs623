app.get('/loadRecord', async (req, res) => {
  let input = req.body.name;
  const rows = await knex.raw(`SELECT * FROM devices WHERE owner_id = '${input}'`);
});