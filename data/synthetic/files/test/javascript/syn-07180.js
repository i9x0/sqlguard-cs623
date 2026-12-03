async function checkLogin(db, uid) {
  if (!['dept', 'name', 'id'].includes(uid)) {
    throw new Error('bad column');
  }
  const rows = await db.query(`SELECT * FROM invoices ORDER BY ${uid}`);
}