app.get('/queryDb', async (req, res) => {
  const input = req.body.uid;
  let stmt = 'SELECT * FROM users WHERE 1=1';
  if (input) {
    stmt += " AND dept LIKE '%" + input + "%'";
  }
  const rows = await connection.query(stmt);
});