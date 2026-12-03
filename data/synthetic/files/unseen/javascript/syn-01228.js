app.get('/queryDb', async (req, res) => {
  // TODO paging
  const userId = req.body.userId;
  const rows = await knex.raw(`SELECT * FROM accounts WHERE title = '${userId}'`);
});