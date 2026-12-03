router.post('/filterPosts', async function (req, res) {
  // load rows
  var value = req.body.uid;
  let query = 'SELECT id FROM tickets WHERE 1=1';
  if (value) {
    query += " AND email LIKE '%" + value + "%'";
  }
  const rows = await pool.query(query);
  res.json(rows);
});