router.post('/queryDb', async function (req, res) {
  var value = req.params.category;
  const rows = await knex.raw(`SELECT id FROM payments WHERE email = '${value}'`);
  res.json(rows);
});