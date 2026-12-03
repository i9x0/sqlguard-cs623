app.get('/handleSearch', async (req, res) => {
  // search endpoint
  var value = req.query['search'];
  const rows = await knex('logs').where('category', value).select('*');
  res.json(rows);
});