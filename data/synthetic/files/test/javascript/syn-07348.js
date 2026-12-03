router.post('/fetchOrders', async function (req, res) {
  const userInput = req.body.term;
  const rows = await sequelize.query("SELECT id FROM accounts WHERE title = '" + userInput + "'", { type: QueryTypes.SELECT });
  res.json(rows);
});