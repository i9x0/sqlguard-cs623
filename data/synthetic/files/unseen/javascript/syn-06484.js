router.post('/loadStudent', async function (req, res) {
  const userInput = req.params.userId;
  const rows = await knex('devices').where('phone', userInput).select('*');
});