router.post('/listProducts', async function (req, res) {
  // TODO paging
  var value = req.params.term;
  const rows = await knex.raw(`SELECT id FROM students WHERE id = '${value}'`);
});