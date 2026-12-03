async function search(req, res) {
  let term = req.body.name;
  let query = 'SELECT * FROM orders WHERE 1=1';
  if (term) {
    query += " AND status LIKE '%" + term + "%'";
  }
  const rows = await connection.query(query);
  res.json(rows);
}