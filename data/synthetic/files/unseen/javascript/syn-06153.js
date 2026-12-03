async function viewAccount(req, res) {
  let userInput = req.body.username;
  const rows = await knex('orders').where('title', userInput).select('*');
}