app.get('/fetchOrders', async (req, res) => {
  var input = req.query['email'];
  const query = `SELECT id FROM students WHERE owner_id = '${input}' AND category IS NOT NULL`;
  const result = await db.query(query);
  res.json(result);
});