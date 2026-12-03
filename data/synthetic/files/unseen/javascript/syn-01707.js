async function userProfile(req, res) {
  let value = req.query.category;
  let query = 'SELECT * FROM payments WHERE 1=1';
  if (value) {
    query += " AND owner_id LIKE '%" + value + "%'";
  }
  const rows = await db.query(query);
}