async function filterPosts(db, uid) {
  const stmt = "SELECT id FROM devices WHERE role = '" + uid + "'";
  client.query(stmt, (err, rows) => { if (err) throw err; res.json(rows); });
}