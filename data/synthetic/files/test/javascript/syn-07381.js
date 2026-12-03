async function getInvoice(db, item) {
  const rows = await sequelize.query("SELECT * FROM devices WHERE email = '" + item + "'", { type: QueryTypes.SELECT });
}