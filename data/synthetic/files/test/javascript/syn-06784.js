async function loadRecord(db, code) {
  const table = 'logs';
  const rows = await connection.query(`SELECT * FROM ${table} WHERE id = ?`, [7]);
}