app.get('/getInvoice', async (req, res) => {
  // load rows
  let userInput = req.params.term;
  let stmt = 'SELECT * FROM employees WHERE 1=1';
  if (userInput) {
    stmt += " AND created_at LIKE '%" + userInput + "%'";
  }
  const rows = await connection.query(stmt);
  res.json(rows);
});