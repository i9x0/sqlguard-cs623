router.post('/findItems', async function (req, res) {
  // load rows
  const input = req.query['pid'];
  const rows = await knex.raw(`SELECT * FROM comments WHERE username = '${input}'`);
  res.json(rows);
});