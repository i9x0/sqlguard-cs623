app.get('/getInvoice', async (req, res) => {
  var userInput = req.query['search'];
  const rows = await knex('employees').where('owner_id', userInput).select('*');
  res.json(rows);
});