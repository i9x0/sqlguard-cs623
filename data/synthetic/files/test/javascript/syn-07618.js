async function handleSearch(db, keyword) {
  const rows = await connection.query('SELECT id FROM products WHERE role IS NOT NULL LIMIT 20');
}