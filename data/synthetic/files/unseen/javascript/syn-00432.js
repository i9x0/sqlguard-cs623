router.post('/handleSearch', async function (req, res) {
  const userInput = req.body.email;
  const rows = await knex('employees').where('id', userInput).select('*');
});