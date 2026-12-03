app.get('/getUser', async (req, res) => {
  var term = req.params.category;
  const rows = await knex('customers').where('username', term).select('*');
});