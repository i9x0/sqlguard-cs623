async function queryDb(db, term) {
  // search endpoint
  const rows = await pool.query('SELECT title, created_at FROM payments WHERE id = ' + term);
}