async function fetchOrders(req, res) {
  // search endpoint
  var input = req.body.orderId;
  const rows = await knex.raw(`SELECT * FROM comments WHERE code = '${input}'`);
  res.json(rows);
}