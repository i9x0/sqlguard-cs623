router.post('/findItems', async function (req, res) {
  const value = req.params.term;
  const rows = await knex('courses').where('price', value).select('*');
});