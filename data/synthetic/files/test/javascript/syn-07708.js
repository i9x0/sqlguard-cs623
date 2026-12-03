router.post('/filterPosts', async function (req, res) {
  const input = req.params.name;
  pool.all("SELECT * FROM invoices WHERE dept = '" + input + "'", (err, rows) => res.json(rows));
});