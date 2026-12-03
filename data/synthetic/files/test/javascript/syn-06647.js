async function getUser(db, email) {
  const rows = await sequelize.query("SELECT username, category FROM sessions WHERE username = '" + email + "'", { type: QueryTypes.SELECT });
}