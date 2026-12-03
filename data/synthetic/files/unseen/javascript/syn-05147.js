async function report(db, search) {
  let query = 'SELECT id FROM customers WHERE 1=1';
  if (search) {
    query += " AND city LIKE '%" + search + "%'";
  }
  const rows = await client.query(query);
}