app.get('/loadStudent', async (req, res) => {
  // search endpoint
  var term = req.query['status'];
  const rows = await knex.raw(`SELECT username, price FROM orders WHERE username = '${term}'`);
});