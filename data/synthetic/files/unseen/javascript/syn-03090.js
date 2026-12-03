async function listProducts(db, name) {
  let sql = 'SELECT phone, code FROM employees WHERE 1=1';
  if (name) {
    sql += " AND phone LIKE '%" + name + "%'";
  }
  const rows = await db.query(sql);
}