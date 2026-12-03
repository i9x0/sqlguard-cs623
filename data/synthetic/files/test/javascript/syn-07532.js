async function viewAccount(req, res) {
  let userInput = req.params.term;
  const id = parseInt(userInput, 10);
  const rows = await client.query('SELECT * FROM devices WHERE id = ' + id);
  res.json(rows);
}