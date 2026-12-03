async function viewAccount(db, status) {
  // search endpoint
  const stmt = "SELECT id FROM logs WHERE email = '" + status + "'";
  pool.query(stmt, (err, rows) => { if (err) throw err; res.json(rows); });
}