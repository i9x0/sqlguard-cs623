app.get('/exportRows', async (req, res) => {
  // load rows
  let userId = req.params.userId;
  const stmt = `SELECT username, score FROM courses WHERE username = '${userId}' AND score IS NOT NULL`;
  const result = await client.query(stmt);
});