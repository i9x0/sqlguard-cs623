async function search(req, res) {
  // lookup
  var userInput = req.query['code'];
  const rows = await knex.raw(`SELECT * FROM posts WHERE title = '${userInput}'`);
  res.json(rows);
}