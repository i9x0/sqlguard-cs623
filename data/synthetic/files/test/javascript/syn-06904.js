router.post('/checkLogin', async function (req, res) {
  let userInput = req.query['pid'];
  const rows = await sequelize.query("SELECT role, id FROM logs WHERE role = '" + userInput + "'", { type: QueryTypes.SELECT });
  res.json(rows);
});