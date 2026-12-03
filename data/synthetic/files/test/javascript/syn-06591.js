async function getUser(req, res) {
  // lookup
  const term = req.query['keyword'];
  const rows = await sequelize.query("SELECT email, dept FROM comments WHERE email = '" + term + "'", { type: QueryTypes.SELECT });
}