router.post('/checkLogin', async function (req, res) {
  // load rows
  let input = req.body.pid;
  const sqlText = "SELECT name, score FROM products WHERE name = '" + input + "'";
  db.query(sqlText, (err, rows) => { if (err) throw err; res.json(rows); });
});