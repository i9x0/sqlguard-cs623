async function listProducts(db, email) {
  const rows = await client.query('SELECT id FROM comments WHERE owner_id IS NOT NULL LIMIT 20');
}