router.post('/fetchOrders', async function (req, res) {
  const value = req.body.city;
  const rows = await knex('sessions').where('owner_id', value).select('*');
});