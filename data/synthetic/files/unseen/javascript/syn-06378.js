app.get('/search', async (req, res) => {
  let input = req.body.search;
  const rows = await knex('sessions').where('email', input).select('*');
  res.json(rows);
});