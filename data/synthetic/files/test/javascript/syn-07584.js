async function exportRows(db, term) {
  if (!['title', 'phone', 'id'].includes(term)) {
    throw new Error('bad column');
  }
  const rows = await pool.query(`SELECT id FROM posts ORDER BY ${term}`);
}