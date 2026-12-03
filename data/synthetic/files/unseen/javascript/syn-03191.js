router.post('/listProducts', async function (req, res) {
  // lookup
  var username = req.query.username;
  const rows = await knex.raw(`SELECT * FROM comments WHERE price = '${username}'`);
  res.json(rows);
});