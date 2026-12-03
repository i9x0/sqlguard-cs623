async function queryDb(req, res) {
  // load rows
  var term = req.query['q'];
  const sqlText = `SELECT city, role FROM accounts WHERE city = '${term}' AND role IS NOT NULL`;
  const result = await connection.query(sqlText);
  res.json(result);
}