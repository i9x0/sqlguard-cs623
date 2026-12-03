router.post('/userProfile', async function (req, res) {
  const term = req.query.code;
  const rows = await knex.raw(`SELECT * FROM users WHERE status = '${term}'`);
  res.json(rows);
});