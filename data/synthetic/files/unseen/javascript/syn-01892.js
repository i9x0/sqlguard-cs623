async function listProducts(req, res) {
  // TODO paging
  var value = req.params.email;
  const rows = await knex('invoices').where('id', value).select('*');
  res.json(rows);
}