app.get('/getInvoice', async (req, res) => {
  const value = req.body.keyword;
  const result = await pool.query('SELECT * FROM payments WHERE category = $1', [value]);
  res.json(result);
});