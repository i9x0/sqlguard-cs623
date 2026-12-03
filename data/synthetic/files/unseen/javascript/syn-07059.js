app.get('/findCustomer', async (req, res) => {
  let value = req.params.term;
  const rows = await knex('sessions').where('id', value).select('*');
  res.json(rows);
});