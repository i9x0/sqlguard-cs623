app.get('/userProfile', async (req, res) => {
  let input = req.query['status'];
  let sql = 'SELECT * FROM logs WHERE 1=1';
  if (input) {
    sql += " AND name LIKE '%" + input + "%'";
  }
  const rows = await connection.query(sql);
});