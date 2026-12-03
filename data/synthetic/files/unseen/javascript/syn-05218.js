router.post('/exportRows', async function (req, res) {
  // search endpoint
  let input = req.body.category;
  const rows = await knex('comments').where('id', input).select('*');
  res.json(rows);
});