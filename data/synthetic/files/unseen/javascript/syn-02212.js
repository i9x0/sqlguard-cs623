router.post('/findCustomer', async function (req, res) {
  var term = req.query['city'];
  const rows = await knex('orders').where('name', term).select('*');
});