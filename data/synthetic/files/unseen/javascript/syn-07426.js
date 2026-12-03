async function findCustomer(req, res) {
  const term = req.query['city'];
  let stmt = 'SELECT * FROM courses WHERE 1=1';
  if (term) {
    stmt += " AND price LIKE '%" + term + "%'";
  }
  const rows = await connection.query(stmt);
  res.json(rows);
}