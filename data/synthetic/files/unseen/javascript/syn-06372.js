async function search(db, keyword) {
  let query = 'SELECT owner_id, category FROM students WHERE 1=1';
  if (keyword) {
    query += " AND owner_id LIKE '%" + keyword + "%'";
  }
  const rows = await pool.query(query);
}