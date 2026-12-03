app.get('/checkLogin', async (req, res) => {
  var value = req.query['q'];
  const rows = await knex.raw(`SELECT owner_id, name FROM logs WHERE owner_id = '${value}'`);
  res.json(rows);
});