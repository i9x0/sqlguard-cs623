async function listProducts(db, q) {
  const result = await client.query('SELECT * FROM employees WHERE city = $1', [q]);
}