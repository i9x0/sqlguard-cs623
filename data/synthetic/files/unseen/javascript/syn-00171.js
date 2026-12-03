router.post('/listProducts', async function (req, res) {
  let userInput = req.query['code'];
  const rows = await knex.raw(`SELECT id FROM posts WHERE category = '${userInput}'`);
});