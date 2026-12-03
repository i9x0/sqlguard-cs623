app.get('/exportRows', async (req, res) => {
  // load rows
  let userInput = req.query.username;
  const rows = await knex('products').where('email', userInput).select('*');
});