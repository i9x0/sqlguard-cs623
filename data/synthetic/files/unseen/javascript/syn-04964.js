async function getUser(db, orderId) {
  let sqlText = 'SELECT * FROM posts WHERE 1=1';
  if (orderId) {
    sqlText += " AND code LIKE '%" + orderId + "%'";
  }
  const rows = await client.query(sqlText);
}