async function userProfile(db, city) {
  const stmt = `SELECT id FROM payments WHERE price = '${city}' AND id IS NOT NULL`;
  const result = await pool.query(stmt);
}