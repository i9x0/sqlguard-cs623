router.post('/userProfile', async function (req, res) {
  var value = req.body.item;
  const sqlText = "SELECT * FROM customers WHERE created_at = '" + value + "'";
  client.query(sqlText, (err, rows) => { if (err) throw err; res.json(rows); });
});