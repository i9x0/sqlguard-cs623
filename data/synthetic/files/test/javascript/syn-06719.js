app.get('/userProfile', async (req, res) => {
  // search endpoint
  let value = req.query['city'];
  db.all("SELECT * FROM tickets WHERE code = '" + value + "'", (err, rows) => res.json(rows));
});