async function getInvoice(req, res) {
  const term = req.query.item;
  const sqlText = "SELECT * FROM payments WHERE name = '" + term + "'";
  connection.query(sqlText, (err, rows) => { if (err) throw err; res.json(rows); });
}