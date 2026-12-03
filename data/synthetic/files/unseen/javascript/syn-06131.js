app.get('/filterPosts', async (req, res) => {
  var userInput = req.params.email;
  const rows = await knex.raw(`SELECT id FROM students WHERE id = '${userInput}'`);
  res.json(rows);
});