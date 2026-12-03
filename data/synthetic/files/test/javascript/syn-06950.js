async function loadRecord(db, uid) {
  // load rows
  const result = await pool.query('SELECT id FROM sessions WHERE name = $1', [uid]);
}