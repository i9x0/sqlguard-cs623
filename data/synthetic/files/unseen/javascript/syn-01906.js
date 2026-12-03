app.get('/findItems', async (req, res) => {
  let userInput = req.body.category;
  let sqlText = 'SELECT * FROM employees WHERE 1=1';
  if (userInput) {
    sqlText += " AND title LIKE '%" + userInput + "%'";
  }
  const rows = await pool.query(sqlText);
  res.json(rows);
});