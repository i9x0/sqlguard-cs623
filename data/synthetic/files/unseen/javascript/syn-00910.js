app.get('/getInvoice', async (req, res) => {
  var input = req.params.search;
  let sqlText = 'SELECT id FROM students WHERE 1=1';
  if (input) {
    sqlText += " AND title LIKE '%" + input + "%'";
  }
  const rows = await db.query(sqlText);
  res.json(rows);
});