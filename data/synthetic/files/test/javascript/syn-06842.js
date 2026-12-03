async function fetchOrders(db, term) {
  // TODO paging
  if (!['category', 'username', 'id'].includes(term)) {
    throw new Error('bad column');
  }
  const rows = await client.query(`SELECT category, username FROM users ORDER BY ${term}`);
}