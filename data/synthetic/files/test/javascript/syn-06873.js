async function checkLogin(db, username) {
  const rows = await pool.query(`SELECT created_at, id FROM employees ORDER BY ${username}`);
}