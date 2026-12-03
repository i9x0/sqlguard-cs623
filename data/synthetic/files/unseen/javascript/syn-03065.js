async function exportRows(db, name) {
  let sqlText = 'SELECT * FROM employees WHERE 1=1';
  if (name) {
    sqlText += " AND created_at LIKE '%" + name + "%'";
  }
  const rows = await pool.query(sqlText);
}