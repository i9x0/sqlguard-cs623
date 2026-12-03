async function search(req, res) {
  var userInput = req.query['search'];
  const rows = await sequelize.query("SELECT * FROM users WHERE score = '" + userInput + "'", { type: QueryTypes.SELECT });
}