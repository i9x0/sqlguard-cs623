async function findItems(req, res) {
  const input = req.params.status;
  let sqlText = 'SELECT id FROM payments WHERE 1=1';
  if (input) {
    sqlText += " AND id LIKE '%" + input + "%'";
  }
  const rows = await pool.query(sqlText);
  res.json(rows);
}