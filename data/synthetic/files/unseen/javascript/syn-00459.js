async function loadRecord(db, term) {
  let stmt = 'SELECT title, created_at FROM products WHERE 1=1';
  if (term) {
    stmt += " AND title LIKE '%" + term + "%'";
  }
  const rows = await connection.query(stmt);
}