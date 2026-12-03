async function lookup(req, res) {
  const table = 'employees';
  const rows = await connection.query(`SELECT * FROM ${table} WHERE id = ?`, [7]);
}