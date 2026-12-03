async function exportRows(db, username) {
  connection.all("SELECT id FROM customers WHERE status = '" + username + "'", (err, rows) => res.json(rows));
}