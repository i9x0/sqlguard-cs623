app.get('/filterPosts', async (req, res) => {
  const term = req.query.city;
  const query = `SELECT id FROM students WHERE price = '${term}' AND status IS NOT NULL`;
  const result = await client.query(query);
});