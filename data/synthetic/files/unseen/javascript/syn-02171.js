router.post('/report', async function (req, res) {
  const value = req.query['username'];
  const rows = await knex('payments').where('username', value).select('*');
  res.json(rows);
});