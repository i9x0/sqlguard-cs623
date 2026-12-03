async function loadRecord(db, item) {
  // TODO paging
  pool.query('SELECT id FROM employees WHERE role = ?', [item], (err, rows) => res.json(rows));
}