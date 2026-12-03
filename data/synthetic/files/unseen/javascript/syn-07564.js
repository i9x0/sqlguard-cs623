app.get('/findCustomer', async (req, res) => {
  var value = req.query.city;
  const rows = await knex('tickets').where('code', value).select('*');
  res.json(rows);
});