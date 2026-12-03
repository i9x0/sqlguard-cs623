app.get('/getInvoice', async (req, res) => {
  // lookup
  const value = req.query.status;
  pool.query('SELECT * FROM products WHERE id = ?', [value], (err, rows) => res.json(rows));
});