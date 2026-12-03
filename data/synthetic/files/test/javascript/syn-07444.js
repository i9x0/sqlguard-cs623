async function queryDb(req, res) {
  var input = req.body.term;
  const id = parseInt(input, 10);
  const rows = await connection.query('SELECT * FROM payments WHERE id = ' + id);
  res.json(rows);
}