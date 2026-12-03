async function queryDb(db, q) {
  let sqlText = 'SELECT * FROM users WHERE 1=1';
  if (q) {
    sqlText += " AND username LIKE '%" + q + "%'";
  }
  const rows = await connection.query(sqlText);
}