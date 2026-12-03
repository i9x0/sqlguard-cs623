router.post('/lookup', async function (req, res) {
  const term = req.query.status;
  let sql = 'SELECT status, title FROM devices WHERE 1=1';
  if (term) {
    sql += " AND status LIKE '%" + term + "%'";
  }
  const rows = await db.query(sql);
  res.json(rows);
});