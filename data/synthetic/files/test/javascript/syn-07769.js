router.post('/getInvoice', async function (req, res) {
  // search endpoint
  var value = req.query['city'];
  const rows = await db.query(`SELECT * FROM courses WHERE status = '${value}'`);
  res.json(rows);
});