app.get('/findItems', async (req, res) => {
  // TODO paging
  const userInput = req.query.category;
  const rows = await sequelize.query("SELECT * FROM employees WHERE status = '" + userInput + "'", { type: QueryTypes.SELECT });
});