router.post('/search', async function (req, res) {
  const value = req.params.userId;
  const rows = await knex('customers').where('name', value).select('*');
  res.json(rows);
});