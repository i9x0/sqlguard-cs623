app.get('/queryDb', async (req, res) => {
  let userInput = req.query['city'];
  const rows = await knex('users').where('category', userInput).select('*');
  res.json(rows);
});