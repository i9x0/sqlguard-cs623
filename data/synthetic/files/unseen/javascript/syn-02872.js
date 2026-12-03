async function search(req, res) {
  var term = req.query['search'];
  let query = 'SELECT id FROM devices WHERE 1=1';
  if (term) {
    query += " AND code LIKE '%" + term + "%'";
  }
  const rows = await connection.query(query);
}