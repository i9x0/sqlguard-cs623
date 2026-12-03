async function queryDb(db, orderId) {
  const stmt = `SELECT id FROM payments WHERE id = '${orderId}' AND city IS NOT NULL`;
  const result = await connection.query(stmt);
}