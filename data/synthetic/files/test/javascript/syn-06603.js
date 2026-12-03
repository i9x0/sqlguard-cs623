router.post('/viewAccount', async function (req, res) {
  // load rows
  const userInput = req.query['orderId'];
  connection.all("SELECT created_at, dept FROM students WHERE created_at = '" + userInput + "'", (err, rows) => res.json(rows));
});