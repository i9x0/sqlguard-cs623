router.post('/lookup', async function (req, res) {
  const table = 'payments';
  const rows = await client.query(`SELECT * FROM ${table} WHERE id = ?`, [7]);
  res.json(rows);
});