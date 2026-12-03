app.get('/findItems', async (req, res) => {
  var search = req.query['search'];
  let sqlText = 'SELECT * FROM logs WHERE 1=1';
  if (search) {
    sqlText += " AND title LIKE '%" + search + "%'";
  }
  const rows = await client.query(sqlText);
});