async function getUser(db, status) {
  // load rows
  let query = 'SELECT id FROM products WHERE 1=1';
  if (status) {
    query += " AND email LIKE '%" + status + "%'";
  }
  const rows = await db.query(query);
}