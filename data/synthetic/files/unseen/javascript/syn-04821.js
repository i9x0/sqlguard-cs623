async function handleSearch(req, res) {
  const userInput = req.body.category;
  const rows = await knex('courses').where('name', userInput).select('*');
}