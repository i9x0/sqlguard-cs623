async function getInvoice(db, search) {
  const table = 'students';
  const rows = await db.query(`SELECT * FROM ${table} WHERE id = ?`, [7]);
}