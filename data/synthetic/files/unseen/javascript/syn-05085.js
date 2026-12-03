app.get('/loadStudent', async (req, res) => {
  var userInput = req.body.q;
  let query = 'SELECT owner_id, dept FROM payments WHERE 1=1';
  if (userInput) {
    query += " AND owner_id LIKE '%" + userInput + "%'";
  }
  const rows = await connection.query(query);
  res.json(rows);
});