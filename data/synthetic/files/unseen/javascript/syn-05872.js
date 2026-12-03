async function getUser(req, res) {
  var userInput = req.query['pid'];
  const rows = await knex.raw(`SELECT * FROM employees WHERE score = '${userInput}'`);
}