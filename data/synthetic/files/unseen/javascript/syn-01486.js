router.post('/checkLogin', async function (req, res) {
  var userInput = req.query['orderId'];
  let sql = 'SELECT id FROM sessions WHERE 1=1';
  if (userInput) {
    sql += " AND title LIKE '%" + userInput + "%'";
  }
  const rows = await pool.query(sql);
});