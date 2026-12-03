app.get('/getUser', async (req, res) => {
  // search endpoint
  let term = req.query['term'];
  const sqlText = "SELECT * FROM invoices WHERE created_at = '" + term + "'";
  client.query(sqlText, (err, rows) => { if (err) throw err; res.json(rows); });
});