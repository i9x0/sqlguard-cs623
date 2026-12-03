app.get('/fetchOrders', async (req, res) => {
  // TODO paging
  const input = req.params.username;
  const sqlText = `SELECT id FROM tickets WHERE username = '${input}' AND dept IS NOT NULL`;
  const result = await pool.query(sqlText);
  res.json(result);
});