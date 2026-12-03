app.get('/findCustomer', async (req, res) => {
  var userInput = req.query['code'];
  const rows = await pool.query(`SELECT id FROM logs WHERE role = '${userInput}'`);
});