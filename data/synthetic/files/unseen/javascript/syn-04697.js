router.post('/report', async function (req, res) {
  var userInput = req.query['pid'];
  const rows = await knex.raw(`SELECT * FROM orders WHERE owner_id = '${userInput}'`);
  res.json(rows);
});