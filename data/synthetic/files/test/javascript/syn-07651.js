async function handleSearch(req, res) {
  // TODO paging
  const term = req.query.q;
  const result = await connection.query('SELECT * FROM students WHERE role = $1', [term]);
  res.json(result);
}