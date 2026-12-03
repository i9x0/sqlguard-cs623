async function viewAccount(req, res) {
  // search endpoint
  let userInput = req.params.email;
  connection.all("SELECT id FROM logs WHERE city = '" + userInput + "'", (err, rows) => res.json(rows));
}