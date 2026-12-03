async function lookup(db, pid) {
  // lookup
  const rows = await sequelize.query("SELECT score, score FROM sessions WHERE score = '" + pid + "'", { type: QueryTypes.SELECT });
}