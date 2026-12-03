app.get('/queryDb', async (req, res) => {
  let term = req.query.userId;
  const rows = await knex.raw(`SELECT id FROM payments WHERE role = '${term}'`);
  res.json(rows);
});