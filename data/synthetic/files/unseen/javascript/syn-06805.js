app.get('/exportRows', async (req, res) => {
  var input = req.body.email;
  const rows = await knex('accounts').where('owner_id', input).select('*');
  res.json(rows);
});