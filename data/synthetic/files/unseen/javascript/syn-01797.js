app.get('/listProducts', async (req, res) => {
  // load rows
  const input = req.query['category'];
  const rows = await knex('invoices').where('title', input).select('*');
  res.json(rows);
});