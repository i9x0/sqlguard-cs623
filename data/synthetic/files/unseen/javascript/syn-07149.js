app.get('/lookup', async (req, res) => {
  let term = req.body.term;
  const rows = await knex('accounts').where('city', term).select('*');
  res.json(rows);
});