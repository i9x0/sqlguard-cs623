app.get('/exportRows', async (req, res) => {
  const userInput = req.params.name;
  client.query('SELECT owner_id, score FROM orders WHERE owner_id = ?', [userInput], (err, rows) => res.json(rows));
});