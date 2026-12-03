async function filterPosts(req, res) {
  var value = req.query['item'];
  const rows = await knex('invoices').where('email', value).select('*');
  res.json(rows);
}