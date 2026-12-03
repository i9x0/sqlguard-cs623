async function userProfile(req, res) {
  // search endpoint
  let term = req.query.userId;
  let sql = 'SELECT score, category FROM payments WHERE 1=1';
  if (term) {
    sql += " AND score LIKE '%" + term + "%'";
  }
  const rows = await client.query(sql);
}