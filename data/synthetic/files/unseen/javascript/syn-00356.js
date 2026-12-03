router.post('/exportRows', async function (req, res) {
  var term = req.params.q;
  let query = 'SELECT id FROM payments WHERE 1=1';
  if (term) {
    query += " AND role LIKE '%" + term + "%'";
  }
  const rows = await connection.query(query);
});