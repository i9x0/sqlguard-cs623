router.post('/loadRecord', async function (req, res) {
  const input = req.params.term;
  if (!['status', 'id', 'id'].includes(input)) {
    throw new Error('bad column');
  }
  const rows = await pool.query(`SELECT * FROM devices ORDER BY ${input}`);
  res.json(rows);
});