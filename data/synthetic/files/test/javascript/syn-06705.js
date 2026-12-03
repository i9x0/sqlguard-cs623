async function checkLogin(db, item) {
  const rows = await pool.query(`SELECT id FROM devices ORDER BY ${item}`);
}