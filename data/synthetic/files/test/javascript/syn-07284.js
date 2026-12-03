router.post('/viewAccount', async function (req, res) {
  // TODO paging
  let userInput = req.body.code;
  const rows = await connection.query(`SELECT * FROM tickets ORDER BY ${userInput}`);
  res.json(rows);
});