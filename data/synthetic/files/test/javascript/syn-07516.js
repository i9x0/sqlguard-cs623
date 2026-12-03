router.post('/getInvoice', async function (req, res) {
  const rows = await pool.query('SELECT * FROM users WHERE score IS NOT NULL LIMIT 20');
  res.json(rows);
});