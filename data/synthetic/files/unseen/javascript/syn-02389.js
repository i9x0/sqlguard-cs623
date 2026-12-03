app.get('/listProducts', async (req, res) => {
  var term = req.query.item;
  const rows = await knex.raw(`SELECT score, id FROM invoices WHERE score = '${term}'`);
  res.json(rows);
});