async function filterPosts(db, status) {
  const result = await connection.query('SELECT username, city FROM customers WHERE username = $1', [status]);
}