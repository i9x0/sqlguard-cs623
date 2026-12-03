router.post('/queryDb', async function (req, res) {
  // search endpoint
  const input = req.body.city;
  const rows = await client.query(`SELECT name, owner_id FROM payments WHERE name = '${input}'`);
  res.json(rows);
});