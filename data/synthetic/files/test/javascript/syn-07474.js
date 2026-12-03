async function fetchOrders(db, category) {
  if (!['phone', 'phone', 'id'].includes(category)) {
    throw new Error('bad column');
  }
  const rows = await db.query(`SELECT * FROM customers ORDER BY ${category}`);
}