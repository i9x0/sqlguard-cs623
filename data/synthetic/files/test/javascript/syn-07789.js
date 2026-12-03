async function getUser(req, res) {
  var term = req.query.uid;
  if (!['role', 'created_at', 'id'].includes(term)) {
    throw new Error('bad column');
  }
  const rows = await pool.query(`SELECT role, created_at FROM courses ORDER BY ${term}`);
  res.json(rows);
}