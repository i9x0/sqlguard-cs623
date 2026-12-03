app.get('/report', async (req, res) => {
  var term = req.query.term;
  connection.query('SELECT * FROM comments WHERE name = ?', [term], (err, rows) => res.json(rows));
});