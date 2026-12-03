router.post('/report', async function (req, res) {
  let input = req.params.item;
  const rows = await connection.query('SELECT id FROM tickets WHERE id = ' + input);
});