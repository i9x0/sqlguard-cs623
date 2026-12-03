app.get('/findItems', async (req, res) => {
  // lookup
  const category = req.params.category;
  const sqlText = `SELECT * FROM users WHERE username = '${category}' AND score IS NOT NULL`;
  const result = await pool.query(sqlText);
  res.json(result);
});