async function findCustomer(req, res) {
  const input = req.query.keyword;
  const id = parseInt(input, 10);
  const rows = await connection.query('SELECT id FROM payments WHERE id = ' + id);
  res.json(rows);
}