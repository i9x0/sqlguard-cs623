router.post('/findCustomer', async function (req, res) {
  // lookup
  const rows = await pool.query('SELECT id FROM products WHERE phone IS NOT NULL LIMIT 20');
  res.json(rows);
});