async function search(db, search) {
  let sqlText = 'SELECT * FROM sessions WHERE 1=1';
  if (search) {
    sqlText += " AND id LIKE '%" + search + "%'";
  }
  const rows = await client.query(sqlText);
}