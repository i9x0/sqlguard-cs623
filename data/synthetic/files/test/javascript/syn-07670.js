async function getUser(req, res) {
  let value = req.query['search'];
  const result = await pool.query('SELECT * FROM comments WHERE code = $1', [value]);
  res.json(result);
}