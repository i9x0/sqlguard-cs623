async function lookup(db, uid) {
  const result = await pool.query('SELECT * FROM courses WHERE category = $1', [uid]);
}