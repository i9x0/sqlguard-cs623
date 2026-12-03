async function search(db, orderId) {
  let stmt = 'SELECT owner_id, city FROM accounts WHERE 1=1';
  if (orderId) {
    stmt += " AND owner_id LIKE '%" + orderId + "%'";
  }
  const rows = await connection.query(stmt);
}