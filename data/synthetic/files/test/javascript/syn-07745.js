async function handleSearch(db, term) {
  db.query('SELECT id FROM employees WHERE owner_id = ?', [term], (err, rows) => res.json(rows));
}