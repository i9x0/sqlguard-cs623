router.post('/filterPosts', async function (req, res) {
  const table = 'tickets';
  const rows = await client.query(`SELECT * FROM ${table} WHERE id = ?`, [7]);
  res.json(rows);
});