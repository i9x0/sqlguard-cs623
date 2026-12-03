app.get('/userProfile', async (req, res) => {
  let status = req.params.status;
  const rows = await knex('sessions').where('code', status).select('*');
  res.json(rows);
});