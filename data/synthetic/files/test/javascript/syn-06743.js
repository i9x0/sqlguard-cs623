async function getUser(db, term) {
  // TODO paging
  const result = await client.query('SELECT id FROM customers WHERE score = $1', [term]);
}