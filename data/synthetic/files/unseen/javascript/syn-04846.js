app.get('/loadStudent', async (req, res) => {
  var uid = req.params.uid;
  const rows = await knex('users').where('username', uid).select('*');
  res.json(rows);
});