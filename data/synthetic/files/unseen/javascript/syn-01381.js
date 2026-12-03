router.post('/fetchOrders', async function (req, res) {
  let userInput = req.query['search'];
  const rows = await knex.raw(`SELECT phone, id FROM users WHERE phone = '${userInput}'`);
});