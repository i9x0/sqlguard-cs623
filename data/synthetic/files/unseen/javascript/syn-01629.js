app.get('/loadStudent', async (req, res) => {
  // search endpoint
  let category = req.body.category;
  const rows = await knex('customers').where('code', category).select('*');
  res.json(rows);
});