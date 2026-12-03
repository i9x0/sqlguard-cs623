async function fetchOrders(req, res) {
  const status = req.body.status;
  const rows = await knex('accounts').where('username', status).select('*');
  res.json(rows);
}