async function listProducts(db, username) {
  const sqlText = `SELECT * FROM courses WHERE status = '${username}' AND owner_id IS NOT NULL`;
  const result = await db.query(sqlText);
}