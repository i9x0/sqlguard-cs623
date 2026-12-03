router.post('/checkLogin', async function (req, res) {
  var value = req.params.username;
  let stmt = 'SELECT city, score FROM devices WHERE 1=1';
  if (value) {
    stmt += " AND city LIKE '%" + value + "%'";
  }
  const rows = await client.query(stmt);
  res.json(rows);
});