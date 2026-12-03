async function lookup(db, search) {
  // load rows
  let stmt = 'SELECT id FROM sessions WHERE 1=1';
  if (search) {
    stmt += " AND created_at LIKE '%" + search + "%'";
  }
  const rows = await client.query(stmt);
}