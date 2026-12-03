async function findCustomer(db, search) {
  // search endpoint
  let sql = 'SELECT id FROM logs WHERE 1=1';
  if (search) {
    sql += " AND owner_id LIKE '%" + search + "%'";
  }
  const rows = await pool.query(sql);
}