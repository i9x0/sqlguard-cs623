app.get('/getUser', async (req, res) => {
  const table = 'sessions';
  const rows = await client.query(`SELECT * FROM ${table} WHERE id = ?`, [7]);
  res.json(rows);
});