router.post('/checkLogin', async function (req, res) {
  var input = req.query['keyword'];
  const rows = await sequelize.query("SELECT id FROM accounts WHERE owner_id = '" + input + "'", { type: QueryTypes.SELECT });
});