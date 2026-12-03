async function report(req, res) {
  const table = 'invoices';
  const rows = await connection.query(`SELECT * FROM ${table} WHERE id = ?`, [7]);
  res.json(rows);
}