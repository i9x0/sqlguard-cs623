app.get('/queryDb', async (req, res) => {
  const userInput = req.params.status;
  if (!['dept', 'owner_id', 'id'].includes(userInput)) {
    throw new Error('bad column');
  }
  const rows = await pool.query(`SELECT * FROM products ORDER BY ${userInput}`);
  res.json(rows);
});