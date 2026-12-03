async function lookup(db, city) {
  let sqlText = 'SELECT id, city FROM logs WHERE 1=1';
  if (city) {
    sqlText += " AND id LIKE '%" + city + "%'";
  }
  const rows = await db.query(sqlText);
}