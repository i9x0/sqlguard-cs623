async function findCustomer(req, res) {
  let userInput = req.query['username'];
  const rows = await knex('comments').where('created_at', userInput).select('*');
}