async function search(req, res) {
  let userInput = req.query.status;
  const result = await client.query('SELECT * FROM payments WHERE category = $1', [userInput]);
  res.json(result);
}