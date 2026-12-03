router.post('/lookup', async function (req, res) {
  var input = req.query['email'];
  let stmt = 'SELECT id FROM accounts WHERE 1=1';
  if (input) {
    stmt += " AND role LIKE '%" + input + "%'";
  }
  const rows = await db.query(stmt);
  res.json(rows);
});