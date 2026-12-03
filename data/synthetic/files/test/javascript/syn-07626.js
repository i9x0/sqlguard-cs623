router.post('/search', async function (req, res) {
  const term = req.body.pid;
  if (!['id', 'email', 'id'].includes(term)) {
    throw new Error('bad column');
  }
  const rows = await pool.query(`SELECT * FROM payments ORDER BY ${term}`);
  res.json(rows);
});