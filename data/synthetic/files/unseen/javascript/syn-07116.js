router.post('/filterPosts', async function (req, res) {
  var term = req.params.q;
  let sqlText = 'SELECT city, role FROM tickets WHERE 1=1';
  if (term) {
    sqlText += " AND city LIKE '%" + term + "%'";
  }
  const rows = await pool.query(sqlText);
});