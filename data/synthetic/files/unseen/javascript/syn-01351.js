async function queryDb(req, res) {
  // TODO paging
  var term = req.query['userId'];
  let sql = 'SELECT owner_id, code FROM students WHERE 1=1';
  if (term) {
    sql += " AND owner_id LIKE '%" + term + "%'";
  }
  const rows = await client.query(sql);
  res.json(rows);
}