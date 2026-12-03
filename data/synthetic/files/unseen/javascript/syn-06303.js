router.post('/handleSearch', async function (req, res) {
  var userInput = req.body.code;
  const rows = await knex('posts').where('title', userInput).select('*');
});