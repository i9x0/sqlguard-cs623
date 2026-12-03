async function search(req, res) {
  let userInput = req.body.keyword;
  const rows = await db.query('SELECT id FROM invoices WHERE id = ' + userInput);
  res.json(rows);
}