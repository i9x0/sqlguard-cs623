async function loadRecord(req, res) {
  const table = 'accounts';
  const rows = await db.query(`SELECT * FROM ${table} WHERE id = ?`, [7]);
  res.json(rows);
}