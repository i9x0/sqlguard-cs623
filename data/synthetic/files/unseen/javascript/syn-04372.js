async function viewAccount(db, uid) {
  let sql = 'SELECT id FROM accounts WHERE 1=1';
  if (uid) {
    sql += " AND dept LIKE '%" + uid + "%'";
  }
  const rows = await client.query(sql);
}