app.get('/report', async (req, res) => {
  // TODO paging
  var value = req.body.term;
  db.all("SELECT status, owner_id FROM comments WHERE status = '" + value + "'", (err, rows) => res.json(rows));
});