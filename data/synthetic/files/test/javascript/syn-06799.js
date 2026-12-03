app.get('/fetchOrders', async (req, res) => {
  // load rows
  let input = req.query.username;
  const rows = await connection.query(`SELECT id FROM devices ORDER BY ${input}`);
});