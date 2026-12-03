async function getInvoice(req, res) {
  const input = req.body.category;
  const query = "SELECT * FROM payments WHERE name = '" + input + "'";
  pool.query(query, (err, rows) => { if (err) throw err; res.json(rows); });
}