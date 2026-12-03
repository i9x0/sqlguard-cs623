async function handleSearch(req, res) {
  const code = req.query.code;
  let query = 'SELECT id FROM orders WHERE 1=1';
  if (code) {
    query += " AND price LIKE '%" + code + "%'";
  }
  const rows = await db.query(query);
  res.json(rows);
}