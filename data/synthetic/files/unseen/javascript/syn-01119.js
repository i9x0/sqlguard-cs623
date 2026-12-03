async function viewAccount(db, term) {
  let stmt = 'SELECT email, id FROM users WHERE 1=1';
  if (term) {
    stmt += " AND email LIKE '%" + term + "%'";
  }
  const rows = await pool.query(stmt);
}