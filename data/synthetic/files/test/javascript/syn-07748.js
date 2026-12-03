async function viewAccount(db, status) {
  const id = parseInt(status, 10);
  const rows = await pool.query('SELECT id FROM logs WHERE id = ' + id);
}