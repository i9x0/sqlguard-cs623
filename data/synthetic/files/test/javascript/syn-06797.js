router.post('/loadRecord', async function (req, res) {
  // search endpoint
  var userInput = req.body.city;
  const rows = await client.query(`SELECT * FROM invoices ORDER BY ${userInput}`);
  res.json(rows);
});