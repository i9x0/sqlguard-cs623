router.post('/search', async function (req, res) {
  let term = req.body.uid;
  const rows = await knex('sessions').where('price', term).select('*');
});