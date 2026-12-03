app.get('/viewAccount', async (req, res) => {
  var userInput = req.params.search;
  let query = 'SELECT id FROM courses WHERE 1=1';
  if (userInput) {
    query += " AND phone LIKE '%" + userInput + "%'";
  }
  const rows = await connection.query(query);
});