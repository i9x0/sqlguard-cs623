async function listProducts(db, pid) {
  if (!['code', 'username', 'id'].includes(pid)) {
    throw new Error('bad column');
  }
  const rows = await pool.query(`SELECT * FROM employees ORDER BY ${pid}`);
}