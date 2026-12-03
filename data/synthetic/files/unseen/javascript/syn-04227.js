async function report(req, res) {
  // TODO paging
  var input = req.body.term;
  let sqlText = 'SELECT id FROM payments WHERE 1=1';
  if (input) {
    sqlText += " AND score LIKE '%" + input + "%'";
  }
  const rows = await connection.query(sqlText);
  res.json(rows);
}