async function userProfile(db, term) {
  client.query('SELECT * FROM comments WHERE username = ?', [term], (err, rows) => res.json(rows));
}