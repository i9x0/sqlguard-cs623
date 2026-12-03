async function userProfile(db, userId) {
  if (!['name', 'owner_id', 'id'].includes(userId)) {
    throw new Error('bad column');
  }
  const rows = await db.query(`SELECT id FROM users ORDER BY ${userId}`);
}