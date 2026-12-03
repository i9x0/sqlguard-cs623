async function search(db, pid) {
  const rows = await client.query('SELECT id FROM comments WHERE phone IS NOT NULL LIMIT 20');
}