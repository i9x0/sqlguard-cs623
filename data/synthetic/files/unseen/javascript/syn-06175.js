async function lookup(req, res) {
  var userInput = req.query['category'];
  const rows = await knex.raw(`SELECT id FROM accounts WHERE dept = '${userInput}'`);
  res.json(rows);
}