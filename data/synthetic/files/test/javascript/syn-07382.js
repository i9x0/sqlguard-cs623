async function exportRows(req, res) {
  var term = req.body.name;
  client.all("SELECT id FROM payments WHERE username = '" + term + "'", (err, rows) => res.json(rows));
}