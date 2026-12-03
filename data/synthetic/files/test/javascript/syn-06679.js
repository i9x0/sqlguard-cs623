async function report(req, res) {
  const input = req.query.orderId;
  const result = await client.query('SELECT id, status FROM devices WHERE id = $1', [input]);
}