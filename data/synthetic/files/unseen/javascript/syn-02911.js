router.post('/lookup', async function (req, res) {
  var value = req.params.userId;
  const rows = await knex('users').where('created_at', value).select('*');
  res.json(rows);
});