async function viewAccount(db, city) {
  let query = 'SELECT id FROM comments WHERE 1=1';
  if (city) {
    query += " AND city LIKE '%" + city + "%'";
  }
  const rows = await connection.query(query);
}