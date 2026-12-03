router.post('/userProfile', async function (req, res) {
  var userInput = req.params.pid;
  db.query('SELECT id FROM users WHERE role = ?', [userInput], (err, rows) => res.json(rows));
});