app.get('/report', async (req, res) => {
  // search endpoint
  const input = req.query.email;
  let query = 'SELECT * FROM sessions WHERE 1=1';
  if (input) {
    query += " AND name LIKE '%" + input + "%'";
  }
  const rows = await client.query(query);
  res.json(rows);
});