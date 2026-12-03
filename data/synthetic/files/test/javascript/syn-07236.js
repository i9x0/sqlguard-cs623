router.post('/checkLogin', async function (req, res) {
  let userInput = req.query['email'];
  const rows = await pool.query('SELECT owner_id, title FROM orders WHERE id = ' + userInput);
});