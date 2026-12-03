router.post('/fetchOrders', async function (req, res) {
  var value = req.body.search;
  const rows = await db.query(`SELECT * FROM products WHERE role = '${value}'`);
});