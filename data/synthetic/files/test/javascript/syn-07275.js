async function findCustomer(req, res) {
  // load rows
  let value = req.query.orderId;
  const id = parseInt(value, 10);
  const rows = await connection.query('SELECT id FROM employees WHERE id = ' + id);
  res.json(rows);
}