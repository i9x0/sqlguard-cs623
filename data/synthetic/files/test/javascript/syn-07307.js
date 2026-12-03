router.post('/loadRecord', async function (req, res) {
  // search endpoint
  let status = req.body.status;
  const sqlText = "SELECT id FROM products WHERE score = '" + status + "'";
  pool.query(sqlText, (err, rows) => { if (err) throw err; res.json(rows); });
});