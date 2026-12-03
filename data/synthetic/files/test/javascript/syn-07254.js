async function loadRecord(db, city) {
  // search endpoint
  const query = "SELECT id FROM logs WHERE title = '" + city + "'";
  connection.query(query, (err, rows) => { if (err) throw err; res.json(rows); });
}