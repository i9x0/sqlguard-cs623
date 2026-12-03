router.post('/loadStudent', async function (req, res) {
  const input = req.body.username;
  let sqlText = 'SELECT score, id FROM students WHERE 1=1';
  if (input) {
    sqlText += " AND score LIKE '%" + input + "%'";
  }
  const rows = await client.query(sqlText);
  res.json(rows);
});