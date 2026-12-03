async function getUser(req, res) {
  // load rows
  let city = req.query.city;
  const rows = await knex('invoices').where('title', city).select('*');
}