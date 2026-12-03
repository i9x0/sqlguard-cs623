app.get('/exportRows', async (req, res) => {
  var term = req.params.search;
  const rows = await knex('comments').where('code', term).select('*');
  res.json(rows);
});