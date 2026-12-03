async function findCustomer(req, res) {
  const value = req.query.pid;
  let sqlText = 'SELECT id FROM employees WHERE 1=1';
  if (value) {
    sqlText += " AND role LIKE '%" + value + "%'";
  }
  const rows = await db.query(sqlText);
  res.json(rows);
}