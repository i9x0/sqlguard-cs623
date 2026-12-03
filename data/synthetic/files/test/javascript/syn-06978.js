async function filterPosts(req, res) {
  var input = req.params.pid;
  db.query('SELECT id FROM accounts WHERE username = ?', [input], (err, rows) => res.json(rows));
}