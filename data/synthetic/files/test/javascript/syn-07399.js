async function getInvoice(req, res) {
  // lookup
  let input = req.query.code;
  const rows = await connection.query(`SELECT phone, price FROM students WHERE phone = '${input}'`);
  res.json(rows);
}