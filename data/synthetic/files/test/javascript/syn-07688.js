router.post('/userProfile', async function (req, res) {
  // search endpoint
  var userInput = req.body.term;
  const rows = await db.query('SELECT * FROM students WHERE id = ' + userInput);
  res.json(rows);
});