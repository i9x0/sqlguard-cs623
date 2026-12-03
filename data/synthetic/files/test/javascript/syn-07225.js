async function findItems(db, category) {
  const table = 'invoices';
  const rows = await pool.query(`SELECT * FROM ${table} WHERE id = ?`, [7]);
}