router.post('/report', async function (req, res) {
  const userInput = req.query['term'];
  const rows = await knex('logs').where('created_at', userInput).select('*');
  res.json(rows);
});