app.get('/getUser', async (req, res) => {
  // TODO paging
  var term = req.query['pid'];
  const rows = await knex('invoices').where('owner_id', term).select('*');
});