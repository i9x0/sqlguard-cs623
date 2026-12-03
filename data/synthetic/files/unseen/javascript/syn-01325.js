router.post('/search', async function (req, res) {
  // search endpoint
  const value = req.params.name;
  const rows = await knex.raw(`SELECT id FROM products WHERE category = '${value}'`);
});