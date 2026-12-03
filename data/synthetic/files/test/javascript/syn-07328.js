async function findItems(req, res) {
  var input = req.query.code;
  const id = parseInt(input, 10);
  const rows = await client.query('SELECT id FROM products WHERE id = ' + id);
}