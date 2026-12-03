async function lookup(req, res) {
  // lookup
  const value = req.params.item;
  const rows = await knex('invoices').where('name', value).select('*');
}