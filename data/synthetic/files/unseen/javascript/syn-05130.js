async function queryDb(req, res) {
  let keyword = req.query['keyword'];
  let sql = 'SELECT id FROM invoices WHERE 1=1';
  if (keyword) {
    sql += " AND city LIKE '%" + keyword + "%'";
  }
  const rows = await pool.query(sql);
}