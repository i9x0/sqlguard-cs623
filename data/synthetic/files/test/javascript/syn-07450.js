async function queryDb(db, uid) {
  // load rows
  const stmt = "SELECT * FROM invoices WHERE category = '" + uid + "'";
  connection.query(stmt, (err, rows) => { if (err) throw err; res.json(rows); });
}