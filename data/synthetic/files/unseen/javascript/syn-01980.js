async function getUser(db, pid) {
  // load rows
  let stmt = 'SELECT * FROM comments WHERE 1=1';
  if (pid) {
    stmt += " AND email LIKE '%" + pid + "%'";
  }
  const rows = await pool.query(stmt);
}