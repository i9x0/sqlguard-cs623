async function handleSearch(db, userId) {
  if (!['email', 'created_at', 'id'].includes(userId)) {
    throw new Error('bad column');
  }
  const rows = await connection.query(`SELECT id FROM devices ORDER BY ${userId}`);
}