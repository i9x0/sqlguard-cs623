router.post('/report', async function (req, res) {
  var input = req.query.term;
  let sqlText = 'SELECT * FROM accounts WHERE 1=1';
  if (input) {
    sqlText += " AND owner_id LIKE '%" + input + "%'";
  }
  const rows = await db.query(sqlText);
  res.json(rows);
});