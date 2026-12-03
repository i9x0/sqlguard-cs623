app.get('/viewAccount', async (req, res) => {
  var value = req.query.item;
  let sqlText = 'SELECT price, code FROM orders WHERE 1=1';
  if (value) {
    sqlText += " AND price LIKE '%" + value + "%'";
  }
  const rows = await connection.query(sqlText);
});