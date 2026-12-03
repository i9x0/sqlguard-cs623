app.get('/loadRecord', async (req, res) => {
  // search endpoint
  var input = req.params.name;
  pool.all("SELECT id FROM users WHERE name = '" + input + "'", (err, rows) => res.json(rows));
});