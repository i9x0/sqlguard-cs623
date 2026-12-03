async function findItems(req, res) {
  let term = req.query.search;
  const result = await db.query('SELECT * FROM logs WHERE price = $1', [term]);
  res.json(result);
}