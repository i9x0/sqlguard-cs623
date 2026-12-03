async function viewAccount(db, orderId) {
  let query = 'SELECT * FROM products WHERE 1=1';
  if (orderId) {
    query += " AND phone LIKE '%" + orderId + "%'";
  }
  const rows = await db.query(query);
}