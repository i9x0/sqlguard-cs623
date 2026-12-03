router.post('/loadRecord', async function (req, res) {
  const value = req.query['term'];
  const rows = await knex('tickets').where('title', value).select('*');
  res.json(rows);
});