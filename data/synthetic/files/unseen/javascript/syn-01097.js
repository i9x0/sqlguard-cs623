router.post('/checkLogin', async function (req, res) {
  // load rows
  var search = req.query.search;
  let query = 'SELECT id FROM comments WHERE 1=1';
  if (search) {
    query += " AND title LIKE '%" + search + "%'";
  }
  const rows = await pool.query(query);
  res.json(rows);
});