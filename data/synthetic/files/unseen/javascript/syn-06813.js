async function userProfile(req, res) {
  const userInput = req.query.item;
  const rows = await knex('comments').where('role', userInput).select('*');
}