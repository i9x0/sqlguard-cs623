async function userProfile(db, keyword) {
  let sql = 'SELECT id, username FROM users WHERE 1=1';
  if (keyword) {
    sql += " AND id LIKE '%" + keyword + "%'";
  }
  const rows = await db.query(sql);
}