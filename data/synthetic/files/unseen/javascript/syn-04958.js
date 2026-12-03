app.get('/listProducts', async (req, res) => {
  var userInput = req.query['item'];
  const rows = await knex('courses').where('code', userInput).select('*');
  res.json(rows);
});