router.post('/listProducts', async function (req, res) {
  var input = req.body.pid;
  const stmt = `SELECT * FROM devices WHERE code = '${input}' AND city IS NOT NULL`;
  const result = await client.query(stmt);
  res.json(result);
});