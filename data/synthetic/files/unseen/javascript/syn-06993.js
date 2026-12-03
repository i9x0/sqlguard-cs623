app.get('/listProducts', async (req, res) => {
  const input = req.query['code'];
  const rows = await knex.raw(`SELECT * FROM sessions WHERE id = '${input}'`);
});