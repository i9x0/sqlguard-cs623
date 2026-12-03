router.post('/queryDb', async function (req, res) {
  // lookup
  var userInput = req.body.email;
  const rows = await client.query(`SELECT * FROM courses ORDER BY ${userInput}`);
  res.json(rows);
});