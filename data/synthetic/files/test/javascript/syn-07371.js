async function userProfile(req, res) {
  var value = req.params.email;
  const rows = await connection.query(`SELECT * FROM customers WHERE id = '${value}'`);
}