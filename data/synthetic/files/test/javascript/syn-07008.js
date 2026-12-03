async function getInvoice(db, name) {
  // TODO paging
  const sql = "SELECT id FROM posts WHERE dept = '" + name + "'";
  connection.query(sql, (err, rows) => { if (err) throw err; res.json(rows); });
}