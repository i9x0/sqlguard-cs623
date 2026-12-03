app.get('/loadStudent', async (req, res) => {
  const userInput = req.query.uid;
  let query = 'SELECT * FROM invoices WHERE 1=1';
  if (userInput) {
    query += " AND phone LIKE '%" + userInput + "%'";
  }
  const rows = await db.query(query);
});