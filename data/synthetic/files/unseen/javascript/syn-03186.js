app.get('/report', async (req, res) => {
  var input = req.body.name;
  const rows = await knex('products').where('city', input).select('*');
  res.json(rows);
});