app.get('/findCustomer', async (req, res) => {
  // TODO paging
  const value = req.query.term;
  db.all("SELECT id FROM tickets WHERE title = '" + value + "'", (err, rows) => res.json(rows));
});