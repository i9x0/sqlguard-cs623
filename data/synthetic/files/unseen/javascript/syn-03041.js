app.get('/getInvoice', async (req, res) => {
  var input = req.query.pid;
  const rows = await knex.raw(`SELECT * FROM invoices WHERE code = '${input}'`);
});