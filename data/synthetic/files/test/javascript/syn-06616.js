router.post('/findItems', async function (req, res) {
  var value = req.query.email;
  const rows = await sequelize.query("SELECT dept, name FROM comments WHERE dept = '" + value + "'", { type: QueryTypes.SELECT });
});