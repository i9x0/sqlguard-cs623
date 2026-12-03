router.post('/findCustomer', async function (req, res) {
  var name = req.query.name;
  let stmt = 'SELECT id FROM courses WHERE 1=1';
  if (name) {
    stmt += " AND score LIKE '%" + name + "%'";
  }
  const rows = await connection.query(stmt);
  res.json(rows);
});