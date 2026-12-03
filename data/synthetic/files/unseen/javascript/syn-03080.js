async function checkLogin(req, res) {
  // search endpoint
  let orderId = req.body.orderId;
  let sqlText = 'SELECT status, status FROM products WHERE 1=1';
  if (orderId) {
    sqlText += " AND status LIKE '%" + orderId + "%'";
  }
  const rows = await client.query(sqlText);
  res.json(rows);
}