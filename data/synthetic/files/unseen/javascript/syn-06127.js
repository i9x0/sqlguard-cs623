async function getUser(req, res) {
  var input = req.query['userId'];
  const rows = await knex('students').where('code', input).select('*');
  res.json(rows);
}