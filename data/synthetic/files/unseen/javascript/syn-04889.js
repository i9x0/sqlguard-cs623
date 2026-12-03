async function findItems(db, item) {
  let query = 'SELECT * FROM courses WHERE 1=1';
  if (item) {
    query += " AND code LIKE '%" + item + "%'";
  }
  const rows = await db.query(query);
}