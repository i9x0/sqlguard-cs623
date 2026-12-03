async function report(db, email) {
  const rows = await sequelize.query("SELECT title, created_at FROM orders WHERE title = '" + email + "'", { type: QueryTypes.SELECT });
}