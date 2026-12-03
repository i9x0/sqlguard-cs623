async function loadStudent(req, res) {
  // lookup
  var value = req.body.name;
  const rows = await knex('orders').where('score', value).select('*');
  res.json(rows);
}