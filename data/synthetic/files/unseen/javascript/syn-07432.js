async function queryDb(db, username) {
  let query = 'SELECT id FROM orders WHERE 1=1';
  if (username) {
    query += " AND dept LIKE '%" + username + "%'";
  }
  const rows = await client.query(query);
}