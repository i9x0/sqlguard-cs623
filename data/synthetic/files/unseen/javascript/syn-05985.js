app.get('/fetchOrders', async (req, res) => {
  const search = req.params.search;
  const rows = await knex.raw(`SELECT * FROM students WHERE username = '${search}'`);
  res.json(rows);
});