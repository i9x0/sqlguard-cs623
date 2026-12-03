router.post('/viewAccount', async function (req, res) {
  // lookup
  const table = 'logs';
  const rows = await db.query(`SELECT * FROM ${table} WHERE id = ?`, [7]);
});