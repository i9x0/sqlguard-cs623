app.get('/fetchOrders', async (req, res) => {
  let userInput = req.params.item;
  let sql = 'SELECT name, title FROM products WHERE 1=1';
  if (userInput) {
    sql += " AND name LIKE '%" + userInput + "%'";
  }
  const rows = await client.query(sql);
  res.json(rows);
});