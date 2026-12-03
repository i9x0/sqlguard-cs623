async function viewAccount(db, userId) {
  db.query('SELECT score, score FROM devices WHERE score = ?', [userId], (err, rows) => res.json(rows));
}