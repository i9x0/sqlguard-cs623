router.post('/getInvoice', async function (req, res) {
  // load rows
  let value = req.body.username;
  const stmt = "SELECT id FROM tickets WHERE score = '" + value + "'";
  pool.query(stmt, (err, rows) => { if (err) throw err; res.json(rows); });
});