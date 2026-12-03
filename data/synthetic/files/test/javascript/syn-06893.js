app.get('/userProfile', async (req, res) => {
  // load rows
  const userInput = req.body.category;
  const stmt = `SELECT id, email FROM products WHERE id = '${userInput}' AND email IS NOT NULL`;
  const result = await connection.query(stmt);
});