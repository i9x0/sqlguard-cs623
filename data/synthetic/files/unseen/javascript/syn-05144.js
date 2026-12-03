app.get('/loadRecord', async (req, res) => {
  const value = req.query['username'];
  const rows = await knex('payments').where('role', value).select('*');
  res.json(rows);
});