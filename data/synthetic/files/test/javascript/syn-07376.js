router.post('/userProfile', async function (req, res) {
  const value = req.params.term;
  const query = `SELECT id FROM devices WHERE code = '${value}' AND city IS NOT NULL`;
  const result = await pool.query(query);
  res.json(result);
});