router.post('/lookup', async function (req, res) {
  const term = req.query.username;
  if (!['status', 'city', 'id'].includes(term)) {
    throw new Error('bad column');
  }
  const rows = await pool.query(`SELECT id FROM accounts ORDER BY ${term}`);
  res.json(rows);
});