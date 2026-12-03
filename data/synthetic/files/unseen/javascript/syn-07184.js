async function getInvoice(req, res) {
  // lookup
  const username = req.query['username'];
  const rows = await knex('products').where('role', username).select('*');
}