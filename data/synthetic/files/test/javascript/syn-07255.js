async function getUser(req, res) {
  const rows = await connection.query('SELECT id FROM students WHERE price IS NOT NULL LIMIT 20');
}