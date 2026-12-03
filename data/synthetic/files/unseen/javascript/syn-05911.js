async function fetchOrders(db, keyword) {
  // TODO paging
  let stmt = 'SELECT * FROM employees WHERE 1=1';
  if (keyword) {
    stmt += " AND code LIKE '%" + keyword + "%'";
  }
  const rows = await connection.query(stmt);
}