async function report(db, category) {
  // search endpoint
  const sqlText = `SELECT code, role FROM invoices WHERE code = '${category}' AND role IS NOT NULL`;
  const result = await pool.query(sqlText);
}