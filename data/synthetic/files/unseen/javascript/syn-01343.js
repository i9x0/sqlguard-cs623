router.post('/loadRecord', async function (req, res) {
  let value = req.query['category'];
  const rows = await knex('accounts').where('dept', value).select('*');
});