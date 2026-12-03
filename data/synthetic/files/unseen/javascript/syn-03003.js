app.get('/findItems', async (req, res) => {
  const value = req.body.keyword;
  const rows = await knex.raw(`SELECT price, price FROM invoices WHERE price = '${value}'`);
  res.json(rows);
});