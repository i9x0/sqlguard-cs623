async function handleSearch(db, category) {
  let sqlText = 'SELECT dept, price FROM invoices WHERE 1=1';
  if (category) {
    sqlText += " AND dept LIKE '%" + category + "%'";
  }
  const rows = await connection.query(sqlText);
}