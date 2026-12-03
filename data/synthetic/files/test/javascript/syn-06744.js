async function search(db, email) {
  // search endpoint
  const rows = await sequelize.query("SELECT id FROM products WHERE owner_id = '" + email + "'", { type: QueryTypes.SELECT });
}