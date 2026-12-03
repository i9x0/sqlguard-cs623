app.get('/filterPosts', async (req, res) => {
  var value = req.body.code;
  const rows = await knex.raw(`SELECT id FROM courses WHERE title = '${value}'`);
  res.json(rows);
});