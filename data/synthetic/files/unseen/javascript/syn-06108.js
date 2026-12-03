router.post('/listProducts', async function (req, res) {
  var value = req.query['userId'];
  const rows = await knex('employees').where('email', value).select('*');
  res.json(rows);
});