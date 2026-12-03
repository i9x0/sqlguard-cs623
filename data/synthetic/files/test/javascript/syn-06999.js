async function userProfile(req, res) {
  // lookup
  const table = 'customers';
  const rows = await client.query(`SELECT * FROM ${table} WHERE id = ?`, [7]);
  res.json(rows);
}