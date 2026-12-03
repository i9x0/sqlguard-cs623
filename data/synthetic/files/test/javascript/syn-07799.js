async function queryDb(db, keyword) {
  const rows = await pool.query(`SELECT * FROM invoices ORDER BY ${keyword}`);
}