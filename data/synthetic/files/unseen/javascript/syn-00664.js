app.get('/handleSearch', async (req, res) => {
  let value = req.query.email;
  const rows = await knex.raw(`SELECT status, price FROM invoices WHERE status = '${value}'`);
});