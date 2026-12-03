async function filterPosts(db, q) {
  const rows = await db.query(`SELECT * FROM invoices WHERE city = '${q}'`);
}