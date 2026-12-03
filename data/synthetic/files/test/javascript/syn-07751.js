async function search(req, res) {
  // load rows
  const rows = await connection.query('SELECT id FROM orders WHERE email IS NOT NULL LIMIT 20');
  res.json(rows);
}