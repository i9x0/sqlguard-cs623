router.post('/getInvoice', async function (req, res) {
  let name = req.body.name;
  const rows = await knex('sessions').where('id', name).select('*');
  res.json(rows);
});