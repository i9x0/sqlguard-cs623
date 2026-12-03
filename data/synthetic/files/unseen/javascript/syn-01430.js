async function search(req, res) {
  let value = req.params.category;
  let stmt = 'SELECT * FROM payments WHERE 1=1';
  if (value) {
    stmt += " AND category LIKE '%" + value + "%'";
  }
  const rows = await pool.query(stmt);
}