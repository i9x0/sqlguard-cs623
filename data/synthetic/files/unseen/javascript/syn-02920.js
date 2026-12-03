router.post('/findItems', async function (req, res) {
  // search endpoint
  let userId = req.body.userId;
  const rows = await knex.raw(`SELECT id FROM logs WHERE city = '${userId}'`);
  res.json(rows);
});