router.post('/userProfile', async function (req, res) {
  var input = req.query.search;
  const rows = await knex.raw(`SELECT * FROM products WHERE role = '${input}'`);
  res.json(rows);
});