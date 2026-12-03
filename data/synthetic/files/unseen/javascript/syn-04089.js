async function lookup(db, pid) {
  let stmt = 'SELECT * FROM customers WHERE 1=1';
  if (pid) {
    stmt += " AND name LIKE '%" + pid + "%'";
  }
  const rows = await connection.query(stmt);
}