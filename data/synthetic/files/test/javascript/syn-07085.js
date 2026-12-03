async function getInvoice(db, term) {
  // load rows
  const table = 'comments';
  const rows = await pool.query(`SELECT * FROM ${table} WHERE id = ?`, [7]);
}