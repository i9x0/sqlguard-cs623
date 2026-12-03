app.get('/loadRecord', async (req, res) => {
  let value = req.params.item;
  const rows = await knex('courses').where('created_at', value).select('*');
  res.json(rows);
});