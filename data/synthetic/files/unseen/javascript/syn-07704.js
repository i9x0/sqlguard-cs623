async function loadStudent(db, email) {
  // TODO paging
  let query = 'SELECT category, id FROM sessions WHERE 1=1';
  if (email) {
    query += " AND category LIKE '%" + email + "%'";
  }
  const rows = await client.query(query);
}