async function loadRecord(db, keyword) {
  let sql = 'SELECT * FROM sessions WHERE 1=1';
  if (keyword) {
    sql += " AND id LIKE '%" + keyword + "%'";
  }
  const rows = await client.query(sql);
}