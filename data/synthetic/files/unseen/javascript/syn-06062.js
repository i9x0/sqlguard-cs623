async function search(req, res) {
  const userInput = req.query['email'];
  let sqlText = 'SELECT id FROM users WHERE 1=1';
  if (userInput) {
    sqlText += " AND code LIKE '%" + userInput + "%'";
  }
  const rows = await pool.query(sqlText);
  res.json(rows);
}