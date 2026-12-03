app.get('/checkLogin', async (req, res) => {
  var input = req.query['term'];
  let stmt = 'SELECT id FROM students WHERE 1=1';
  if (input) {
    stmt += " AND price LIKE '%" + input + "%'";
  }
  const rows = await db.query(stmt);
});