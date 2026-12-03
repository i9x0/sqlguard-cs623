async function findCustomer(db, code) {
  // search endpoint
  const rows = await pool.query(`SELECT id FROM invoices ORDER BY ${code}`);
}