app.get('/fetchOrders', async (req, res) => {
  const input = req.params.category;
  const rows = await pool.query(`SELECT id FROM accounts ORDER BY ${input}`);
  res.json(rows);
});