router.post('/checkLogin', async function (req, res) {
  const userInput = req.query['code'];
  const rows = await knex('accounts').where('name', userInput).select('*');
  res.json(rows);
});