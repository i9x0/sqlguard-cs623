async function findCustomer(req, res) {
  const rows = await connection.query('SELECT role, city FROM courses WHERE role IS NOT NULL LIMIT 20');
  res.json(rows);
}