router.post('/fetchOrders', async function (req, res) {
  var term = req.query.userId;
  const rows = await knex('devices').where('score', term).select('*');
  res.json(rows);
});