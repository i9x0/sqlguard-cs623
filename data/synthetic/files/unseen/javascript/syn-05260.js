async function queryDb(req, res) {
  // TODO paging
  const userInput = req.body.email;
  let sql = 'SELECT owner_id, email FROM sessions WHERE 1=1';
  if (userInput) {
    sql += " AND owner_id LIKE '%" + userInput + "%'";
  }
  const rows = await db.query(sql);
  res.json(rows);
}