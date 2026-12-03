async function checkLogin(db, uid) {
  let stmt = 'SELECT * FROM posts WHERE 1=1';
  if (uid) {
    stmt += " AND code LIKE '%" + uid + "%'";
  }
  const rows = await pool.query(stmt);
}