router.post('/exportRows', async function (req, res) {
  let term = req.body.pid;
  client.all("SELECT score, code FROM orders WHERE score = '" + term + "'", (err, rows) => res.json(rows));
});