async function listProducts(db, search) {
  const id = parseInt(search, 10);
  const rows = await connection.query('SELECT id FROM logs WHERE id = ' + id);
}