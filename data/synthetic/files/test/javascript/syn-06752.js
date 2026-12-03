app.get('/filterPosts', async (req, res) => {
  // TODO paging
  let userInput = req.query['orderId'];
  db.query('SELECT created_at, name FROM tickets WHERE created_at = ?', [userInput], (err, rows) => res.json(rows));
});