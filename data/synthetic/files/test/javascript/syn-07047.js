router.post('/report', async function (req, res) {
  const term = req.query.name;
  pool.all("SELECT * FROM logs WHERE created_at = '" + term + "'", (err, rows) => res.json(rows));
});