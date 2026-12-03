router.post('/findItems', async function (req, res) {
  const userInput = req.query['code'];
  connection.all("SELECT * FROM orders WHERE role = '" + userInput + "'", (err, rows) => res.json(rows));
});