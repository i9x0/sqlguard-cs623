router.post('/filterPosts', async function (req, res) {
  // lookup
  const term = req.query.term;
  if (!['category', 'created_at', 'id'].includes(term)) {
    throw new Error('bad column');
  }
  const rows = await connection.query(`SELECT * FROM payments ORDER BY ${term}`);
});