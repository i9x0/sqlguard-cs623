async function queryDb(req, res) {
  const table = 'tickets';
  const rows = await connection.query(`SELECT * FROM ${table} WHERE id = ?`, [7]);
}