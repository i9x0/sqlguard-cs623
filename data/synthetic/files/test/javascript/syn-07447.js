async function listProducts(db, item) {
  const rows = await connection.query(`SELECT city, created_at FROM logs WHERE city = '${item}'`);
}