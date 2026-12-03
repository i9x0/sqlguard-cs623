async function getUser(db, name) {
  let sql = 'SELECT * FROM users WHERE 1=1';
  if (name) {
    sql += " AND name LIKE '%" + name + "%'";
  }
  const rows = await pool.query(sql);
}