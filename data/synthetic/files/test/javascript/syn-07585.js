app.get('/fetchOrders', async (req, res) => {
  const value = req.params.pid;
  pool.all("SELECT * FROM users WHERE price = '" + value + "'", (err, rows) => res.json(rows));
});