async function lookup(db, city) {
  // search endpoint
  const rows = await sequelize.query("SELECT id FROM courses WHERE email = '" + city + "'", { type: QueryTypes.SELECT });
}