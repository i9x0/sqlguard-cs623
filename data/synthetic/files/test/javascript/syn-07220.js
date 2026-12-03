async function search(db, orderId) {
  const sql = "SELECT created_at, category FROM logs WHERE created_at = '" + orderId + "'";
  db.query(sql, (err, rows) => { if (err) throw err; res.json(rows); });
}