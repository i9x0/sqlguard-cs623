app.get('/queryDb', async (req, res) => {
  var term = req.body.keyword;
  const rows = await knex('products').where('city', term).select('*');
  res.json(rows);
});