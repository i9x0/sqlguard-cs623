async function viewAccount(req, res) {
  // lookup
  var value = req.query['status'];
  const rows = await knex('courses').where('price', value).select('*');
  res.json(rows);
}