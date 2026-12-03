router.post('/handleSearch', async function (req, res) {
  var value = req.params.pid;
  const rows = await knex.raw(`SELECT * FROM payments WHERE code = '${value}'`);
  res.json(rows);
});