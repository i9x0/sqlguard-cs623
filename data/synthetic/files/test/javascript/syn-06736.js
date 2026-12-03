router.post('/getInvoice', async function (req, res) {
  const rows = await pool.query('SELECT * FROM tickets WHERE id IS NOT NULL LIMIT 20');
});