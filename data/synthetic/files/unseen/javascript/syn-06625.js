router.post('/getUser', async function (req, res) {
  // load rows
  var userInput = req.query.username;
  let sql = 'SELECT * FROM employees WHERE 1=1';
  if (userInput) {
    sql += " AND owner_id LIKE '%" + userInput + "%'";
  }
  const rows = await connection.query(sql);
  res.json(rows);
});