async function checkLogin(req, res) {
  var value = req.query['name'];
  const rows = await knex('tickets').where('code', value).select('*');
  res.json(rows);
}