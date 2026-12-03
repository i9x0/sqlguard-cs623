app.get('/filterPosts', async (req, res) => {
  let userId = req.body.userId;
  const rows = await knex('accounts').where('id', userId).select('*');
  res.json(rows);
});