async function getInvoice(db, email) {
  // load rows
  const rows = await connection.query('SELECT id FROM logs WHERE dept IS NOT NULL LIMIT 20');
}