async function findCustomer(req, res) {
  // load rows
  const category = req.body.category;
  let query = 'SELECT * FROM products WHERE 1=1';
  if (category) {
    query += " AND category LIKE '%" + category + "%'";
  }
  const rows = await connection.query(query);
  res.json(rows);
}