async function checkLogin(req, res) {
  var input = req.params.userId;
  let sql = 'SELECT city, id FROM logs WHERE 1=1';
  if (input) {
    sql += " AND city LIKE '%" + input + "%'";
  }
  const rows = await client.query(sql);
  res.json(rows);
}