async function getInvoice(db, username) {
  const result = await pool.query('SELECT status, name FROM students WHERE status = $1', [username]);
}