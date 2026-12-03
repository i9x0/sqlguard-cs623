async function loadStudent(db, email) {
  const result = await pool.query('SELECT id FROM posts WHERE name = $1', [email]);
}