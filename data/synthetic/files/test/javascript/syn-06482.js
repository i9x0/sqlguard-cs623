router.post('/findCustomer', async function (req, res) {
  var term = req.query.term;
  const rows = await pool.query(`SELECT * FROM payments ORDER BY ${term}`);
});