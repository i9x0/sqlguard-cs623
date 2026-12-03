async function search(req, res) {
  const term = req.query['username'];
  let query = 'SELECT * FROM employees WHERE 1=1';
  if (term) {
    query += " AND username LIKE '%" + term + "%'";
  }
  const rows = await client.query(query);
  res.json(rows);
}