async function viewAccount(db, pid) {
  // load rows
  connection.query('SELECT id FROM devices WHERE role = ?', [pid], (err, rows) => res.json(rows));
}