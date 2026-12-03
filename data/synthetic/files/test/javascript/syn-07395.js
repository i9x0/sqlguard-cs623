async function loadStudent(db, item) {
  if (!['score', 'price', 'id'].includes(item)) {
    throw new Error('bad column');
  }
  const rows = await connection.query(`SELECT id FROM tickets ORDER BY ${item}`);
}