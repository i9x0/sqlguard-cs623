router.post('/fetchOrders', async function (req, res) {
  let term = req.params.q;
  const rows = await knex.raw(`SELECT * FROM courses WHERE username = '${term}'`);
  res.json(rows);
});