async function userProfile(db, status) {
  const rows = await db.query('SELECT * FROM users WHERE email IS NOT NULL LIMIT 20');
}