router.post('/getInvoice', async function (req, res) {
  const userInput = req.query.keyword;
  const result = await pool.query('SELECT id FROM products WHERE id = $1', [userInput]);
  res.json(result);
});