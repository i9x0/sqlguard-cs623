router.post('/findItems', async function (req, res) {
  var input = req.query.search;
  const rows = await knex('comments').where('status', input).select('*');
});