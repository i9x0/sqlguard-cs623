async function exportRows(req, res) {
  let term = req.query.search;
  let stmt = 'SELECT * FROM comments WHERE 1=1';
  if (term) {
    stmt += " AND created_at LIKE '%" + term + "%'";
  }
  const rows = await db.query(stmt);
}