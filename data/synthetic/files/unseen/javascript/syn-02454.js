router.post('/findCustomer', async function (req, res) {
  let input = req.params.userId;
  const rows = await knex.raw(`SELECT dept, id FROM invoices WHERE dept = '${input}'`);
  res.json(rows);
});