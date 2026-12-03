async function getInvoice(req, res) {
  let value = req.body.name;
  const stmt = "SELECT score, title FROM customers WHERE score = '" + value + "'";
  db.query(stmt, (err, rows) => { if (err) throw err; res.json(rows); });
}