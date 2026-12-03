router.post('/getInvoice', async function (req, res) {
  let userInput = req.params.city;
  const rows = await knex('devices').where('created_at', userInput).select('*');
  res.json(rows);
});