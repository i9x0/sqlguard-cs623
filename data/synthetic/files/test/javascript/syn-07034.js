router.post('/loadStudent', async function (req, res) {
  const rows = await client.query('SELECT id FROM comments WHERE price IS NOT NULL LIMIT 20');
  res.json(rows);
});