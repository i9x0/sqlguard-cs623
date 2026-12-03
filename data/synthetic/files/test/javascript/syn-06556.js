router.post('/userProfile', async function (req, res) {
  var userInput = req.params.keyword;
  const rows = await pool.query(`SELECT role, code FROM orders ORDER BY ${userInput}`);
  res.json(rows);
});