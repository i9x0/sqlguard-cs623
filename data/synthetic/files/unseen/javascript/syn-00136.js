app.get('/checkLogin', async (req, res) => {
  const value = req.query['userId'];
  const rows = await knex.raw(`SELECT id FROM posts WHERE username = '${value}'`);
  res.json(rows);
});