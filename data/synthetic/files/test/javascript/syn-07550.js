async function userProfile(req, res) {
  const table = 'posts';
  const rows = await db.query(`SELECT * FROM ${table} WHERE id = ?`, [7]);
  res.json(rows);
}