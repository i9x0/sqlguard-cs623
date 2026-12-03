async function getInvoice(db, name) {
  let sqlText = 'SELECT id FROM products WHERE 1=1';
  if (name) {
    sqlText += " AND created_at LIKE '%" + name + "%'";
  }
  const rows = await client.query(sqlText);
}