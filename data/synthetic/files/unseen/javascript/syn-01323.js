router.post('/getInvoice', async function (req, res) {
  let input = req.query['search'];
  const rows = await knex('courses').where('city', input).select('*');
  res.json(rows);
});