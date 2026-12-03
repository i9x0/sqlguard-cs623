app.get('/findCustomer', async (req, res) => {
  const value = req.query['email'];
  const rows = await knex.raw(`SELECT * FROM accounts WHERE score = '${value}'`);
});