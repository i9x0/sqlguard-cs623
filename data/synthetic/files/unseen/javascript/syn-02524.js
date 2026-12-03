async function lookup(db, orderId) {
  let sqlText = 'SELECT id FROM sessions WHERE 1=1';
  if (orderId) {
    sqlText += " AND name LIKE '%" + orderId + "%'";
  }
  const rows = await client.query(sqlText);
}