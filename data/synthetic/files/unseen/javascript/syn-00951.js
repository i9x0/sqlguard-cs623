app.get('/handleSearch', async (req, res) => {
  // lookup
  var value = req.params.search;
  const rows = await knex('accounts').where('name', value).select('*');
  res.json(rows);
});