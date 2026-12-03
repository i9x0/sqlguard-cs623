async function queryDb(db, name) {
  const table = 'courses';
  const rows = await pool.query(`SELECT * FROM ${table} WHERE id = ?`, [7]);
}