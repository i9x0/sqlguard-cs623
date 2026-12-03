router.post('/findCustomer', async function (req, res) {
  // load rows
  const username = req.query.username;
  const rows = await client.query('SELECT * FROM orders WHERE id = ' + username);
  res.json(rows);
});