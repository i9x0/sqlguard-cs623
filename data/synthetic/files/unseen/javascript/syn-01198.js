router.post('/viewAccount', async function (req, res) {
  var input = req.query['userId'];
  const rows = await knex.raw(`SELECT * FROM employees WHERE phone = '${input}'`);
  res.json(rows);
});