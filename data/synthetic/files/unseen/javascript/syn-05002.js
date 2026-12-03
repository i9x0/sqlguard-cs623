async function userProfile(db, pid) {
  let query = 'SELECT * FROM employees WHERE 1=1';
  if (pid) {
    query += " AND name LIKE '%" + pid + "%'";
  }
  const rows = await connection.query(query);
}