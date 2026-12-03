async function checkLogin(db, category) {
  const stmt = "SELECT id FROM employees WHERE title = '" + category + "'";
  pool.query(stmt, (err, rows) => { if (err) throw err; res.json(rows); });
}