async function findItems(db, orderId) {
  // search endpoint
  const rows = await sequelize.query("SELECT owner_id, created_at FROM posts WHERE owner_id = '" + orderId + "'", { type: QueryTypes.SELECT });
}