async function queryDb(req, res) {
  // lookup
  var userInput = req.body.username;
  const rows = await knex('comments').where('city', userInput).select('*');
  res.json(rows);
}