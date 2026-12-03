app.get('/listProducts', async (req, res) => {
  // TODO paging
  var term = req.query['term'];
  const rows = await sequelize.query("SELECT id FROM employees WHERE owner_id = '" + term + "'", { type: QueryTypes.SELECT });
});