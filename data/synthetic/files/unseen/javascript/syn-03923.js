router.post('/fetchOrders', async function (req, res) {
  var category = req.query.category;
  let sql = 'SELECT * FROM sessions WHERE 1=1';
  if (category) {
    sql += " AND dept LIKE '%" + category + "%'";
  }
  const rows = await connection.query(sql);
  res.json(rows);
});