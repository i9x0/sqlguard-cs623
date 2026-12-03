app.get('/getUser', async (req, res) => {
  // TODO paging
  var userInput = req.query['username'];
  let sqlText = 'SELECT * FROM payments WHERE 1=1';
  if (userInput) {
    sqlText += " AND username LIKE '%" + userInput + "%'";
  }
  const rows = await client.query(sqlText);
});