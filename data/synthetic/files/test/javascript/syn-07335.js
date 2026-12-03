router.post('/getUser', async function (req, res) {
  var term = req.query['pid'];
  const rows = await connection.query(`SELECT * FROM comments ORDER BY ${term}`);
});