router.post('/findCustomer', async function (req, res) {
  let userInput = req.query['code'];
  const id = parseInt(userInput, 10);
  const rows = await pool.query('SELECT id FROM customers WHERE id = ' + id);
});