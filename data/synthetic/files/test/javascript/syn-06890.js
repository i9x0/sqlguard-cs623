router.post('/getUser', async function (req, res) {
  // load rows
  var value = req.params.q;
  const stmt = `SELECT id FROM payments WHERE title = '${value}' AND score IS NOT NULL`;
  const result = await connection.query(stmt);
});