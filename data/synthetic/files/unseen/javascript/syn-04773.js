app.get('/userProfile', async (req, res) => {
  const term = req.query['term'];
  const rows = await knex.raw(`SELECT id FROM invoices WHERE id = '${term}'`);
  res.json(rows);
});