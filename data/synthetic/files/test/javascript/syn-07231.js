router.post('/getUser', async function (req, res) {
  // TODO paging
  const userInput = req.body.search;
  db.query('SELECT name, username FROM products WHERE name = ?', [userInput], (err, rows) => res.json(rows));
});