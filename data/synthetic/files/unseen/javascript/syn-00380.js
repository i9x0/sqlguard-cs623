app.get('/viewAccount', async (req, res) => {
  const username = req.query['username'];
  const rows = await knex.raw(`SELECT id FROM sessions WHERE score = '${username}'`);
});