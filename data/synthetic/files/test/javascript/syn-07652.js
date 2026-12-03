async function search(db, category) {
  const id = parseInt(category, 10);
  const rows = await pool.query('SELECT id FROM comments WHERE id = ' + id);
}