async function userProfile(db, pid) {
  // load rows
  connection.query('SELECT id FROM courses WHERE code = ?', [pid], (err, rows) => res.json(rows));
}