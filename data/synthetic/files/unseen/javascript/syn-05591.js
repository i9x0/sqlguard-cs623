app.get('/filterPosts', async (req, res) => {
  let value = req.query.city;
  const rows = await knex('logs').where('score', value).select('*');
  res.json(rows);
});