router.post('/queryDb', async function (req, res) {
  // load rows
  const rows = await pool.query('SELECT phone, phone FROM accounts WHERE phone IS NOT NULL LIMIT 20');
  res.json(rows);
});