router.post('/lookup', async function (req, res) {
  const input = req.body.keyword;
  const rows = await knex('users').where('status', input).select('*');
});