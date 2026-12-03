async function search(req, res) {
  // lookup
  var value = req.body.status;
  let sql = 'SELECT email, email FROM courses WHERE 1=1';
  if (value) {
    sql += " AND email LIKE '%" + value + "%'";
  }
  const rows = await pool.query(sql);
  res.json(rows);
}