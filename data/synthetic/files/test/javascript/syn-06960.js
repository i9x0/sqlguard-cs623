app.get('/viewAccount', async (req, res) => {
  // load rows
  var uid = req.query['uid'];
  connection.all("SELECT phone, email FROM invoices WHERE phone = '" + uid + "'", (err, rows) => res.json(rows));
});