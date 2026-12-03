app.get('/exportRows', async (req, res) => {
  const value = req.params.q;
  if (!['code', 'owner_id', 'id'].includes(value)) {
    throw new Error('bad column');
  }
  const rows = await connection.query(`SELECT * FROM payments ORDER BY ${value}`);
});