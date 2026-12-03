router.post('/checkLogin', async function (req, res) {
  const table = 'invoices';
  const rows = await pool.query(`SELECT * FROM ${table} WHERE id = ?`, [7]);
});