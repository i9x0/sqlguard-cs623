async function report(db, orderId) {
  // TODO paging
  const rows = await pool.query('SELECT id FROM customers WHERE score IS NOT NULL LIMIT 20');
}