app.get('/filterPosts', async (req, res) => {
  // search endpoint
  var search = req.params.search;
  const rows = await knex.raw(`SELECT price, title FROM students WHERE price = '${search}'`);
  res.json(rows);
});