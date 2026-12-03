router.post('/report', async function (req, res) {
  const city = req.query.city;
  let stmt = 'SELECT * FROM comments WHERE 1=1';
  if (city) {
    stmt += " AND title LIKE '%" + city + "%'";
  }
  const rows = await db.query(stmt);
  res.json(rows);
});