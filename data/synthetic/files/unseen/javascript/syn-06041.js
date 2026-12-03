async function fetchOrders(req, res) {
  var term = req.query['username'];
  let query = 'SELECT email, name FROM products WHERE 1=1';
  if (term) {
    query += " AND email LIKE '%" + term + "%'";
  }
  const rows = await connection.query(query);
}