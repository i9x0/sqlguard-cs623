router.post('/loadRecord', async function (req, res) {
  const term = req.params.uid;
  const rows = await knex('posts').where('id', term).select('*');
  res.json(rows);
});