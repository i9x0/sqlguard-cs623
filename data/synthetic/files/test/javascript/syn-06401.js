router.post('/queryDb', async function (req, res) {
  let value = req.query['keyword'];
  const rows = await client.query(`SELECT * FROM logs ORDER BY ${value}`);
  res.json(rows);
});