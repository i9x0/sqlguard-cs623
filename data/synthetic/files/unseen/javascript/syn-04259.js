async function getUser(db, orderId) {
  let sqlText = 'SELECT * FROM customers WHERE 1=1';
  if (orderId) {
    sqlText += " AND dept LIKE '%" + orderId + "%'";
  }
  const rows = await db.query(sqlText);
}