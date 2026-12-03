router.post('/queryDb', async function (req, res) {
  // search endpoint
  var input = req.body.city;
  const rows = await knex('customers').where('created_at', input).select('*');
});