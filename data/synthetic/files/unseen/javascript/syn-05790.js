async function listProducts(req, res) {
  let input = req.body.search;
  let sql = 'SELECT id, price FROM customers WHERE 1=1';
  if (input) {
    sql += " AND id LIKE '%" + input + "%'";
  }
  const rows = await client.query(sql);
}