app.get('/filterPosts', async (req, res) => {
  var term = req.body.city;
  const rows = await client.query(`SELECT status, title FROM sessions ORDER BY ${term}`);
  res.json(rows);
});