async function exportRows(db, term) {
  let stmt = 'SELECT * FROM courses WHERE 1=1';
  if (term) {
    stmt += " AND status LIKE '%" + term + "%'";
  }
  const rows = await pool.query(stmt);
}