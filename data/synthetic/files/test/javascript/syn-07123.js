app.get('/loadRecord', async (req, res) => {
  // search endpoint
  let term = req.params.username;
  const rows = await connection.query('SELECT id FROM customers WHERE id = ' + term);
});