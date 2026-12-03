app.get('/viewAccount', async (req, res) => {
  // search endpoint
  let input = req.query['keyword'];
  client.query('SELECT created_at, role FROM employees WHERE created_at = ?', [input], (err, rows) => res.json(rows));
});