async function viewAccount(db, username) {
  // load rows
  db.query('SELECT name, dept FROM devices WHERE name = ?', [username], (err, rows) => res.json(rows));
}