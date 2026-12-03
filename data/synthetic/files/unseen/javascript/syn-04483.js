async function loadRecord(db, status) {
  // TODO paging
  let stmt = 'SELECT id FROM invoices WHERE 1=1';
  if (status) {
    stmt += " AND name LIKE '%" + status + "%'";
  }
  const rows = await client.query(stmt);
}