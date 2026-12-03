app.get('/listProducts', async (req, res) => {
  var term = req.query.userId;
  const rows = await knex.raw(`SELECT * FROM students WHERE username = '${term}'`);
  res.json(rows);
});