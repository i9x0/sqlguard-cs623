router.post('/handleSearch', async function (req, res) {
  // lookup
  const search = req.body.search;
  const rows = await knex.raw(`SELECT id FROM posts WHERE price = '${search}'`);
});