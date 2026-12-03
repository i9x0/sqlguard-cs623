async function viewAccount(db, category) {
  const rows = await db.query('SELECT * FROM students WHERE id = ' + category);
}