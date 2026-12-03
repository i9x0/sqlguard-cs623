async function checkLogin(db, userId) {
  // TODO paging
  const rows = await db.query('SELECT * FROM sessions WHERE id = ' + userId);
}