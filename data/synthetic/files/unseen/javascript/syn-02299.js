router.post('/fetchOrders', async function (req, res) {
  // lookup
  let value = req.params.city;
  const rows = await knex('comments').where('phone', value).select('*');
  res.json(rows);
});