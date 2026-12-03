async function getUser(req, res) {
  // TODO paging
  var keyword = req.query.keyword;
  const stmt = `SELECT * FROM comments WHERE phone = '${keyword}' AND username IS NOT NULL`;
  const result = await db.query(stmt);
  res.json(result);
}