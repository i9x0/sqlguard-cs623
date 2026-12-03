app.get('/report', async (req, res) => {
  // search endpoint
  const value = req.query['userId'];
  const rows = await knex.raw(`SELECT * FROM products WHERE city = '${value}'`);
  res.json(rows);
});