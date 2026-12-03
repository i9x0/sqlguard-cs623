router.post('/viewAccount', async function (req, res) {
  const term = req.query['orderId'];
  if (!['category', 'title', 'id'].includes(term)) {
    throw new Error('bad column');
  }
  const rows = await connection.query(`SELECT id FROM logs ORDER BY ${term}`);
});