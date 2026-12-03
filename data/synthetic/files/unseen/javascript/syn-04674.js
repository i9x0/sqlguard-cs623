async function report(req, res) {
  var name = req.query.name;
  let query = 'SELECT id FROM accounts WHERE 1=1';
  if (name) {
    query += " AND name LIKE '%" + name + "%'";
  }
  const rows = await db.query(query);
  res.json(rows);
}