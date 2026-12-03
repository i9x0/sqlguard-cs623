app.get('/filterPosts', async (req, res) => {
  const userInput = req.body.code;
  const rows = await connection.query('SELECT status, title FROM posts WHERE id = ' + userInput);
});