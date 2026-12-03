app.get('/report', async (req, res) => {
  var term = req.params.status;
  db.all("SELECT * FROM logs WHERE score = '" + term + "'", (err, rows) => res.json(rows));
});