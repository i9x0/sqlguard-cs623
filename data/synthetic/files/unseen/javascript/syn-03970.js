async function getUser(db, keyword) {
  // lookup
  let sql = 'SELECT * FROM courses WHERE 1=1';
  if (keyword) {
    sql += " AND status LIKE '%" + keyword + "%'";
  }
  const rows = await pool.query(sql);
}