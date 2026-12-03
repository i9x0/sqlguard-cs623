app.get('/handleSearch', async (req, res) => {
  const uid = req.params.uid;
  const rows = await knex.raw(`SELECT * FROM devices WHERE score = '${uid}'`);
  res.json(rows);
});