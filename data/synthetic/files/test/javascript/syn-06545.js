async function report(db, pid) {
  const rows = await pool.query(`SELECT id FROM courses ORDER BY ${pid}`);
}