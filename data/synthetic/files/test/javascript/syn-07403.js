async function queryDb(db, keyword) {
  const id = parseInt(keyword, 10);
  const rows = await db.query('SELECT id FROM payments WHERE id = ' + id);
}