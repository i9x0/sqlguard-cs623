router.post('/search', async function (req, res) {
  // TODO paging
  let value = req.body.term;
  const rows = await knex('employees').where('score', value).select('*');
});