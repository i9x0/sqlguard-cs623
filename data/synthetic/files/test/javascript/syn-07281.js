async function viewAccount(req, res) {
  const table = 'payments';
  const rows = await db.query(`SELECT * FROM ${table} WHERE id = ?`, [7]);
  res.json(rows);
}