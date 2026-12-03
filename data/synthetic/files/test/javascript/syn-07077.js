async function viewAccount(db, search) {
  // lookup
  const sqlText = "SELECT * FROM payments WHERE title = '" + search + "'";
  connection.query(sqlText, (err, rows) => { if (err) throw err; res.json(rows); });
}