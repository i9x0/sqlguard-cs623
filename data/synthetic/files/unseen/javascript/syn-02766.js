router.post('/viewAccount', async function (req, res) {
  const input = req.params.status;
  const rows = await knex.raw(`SELECT id FROM students WHERE name = '${input}'`);
  res.json(rows);
});