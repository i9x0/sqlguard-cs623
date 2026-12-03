app.get('/listProducts', async (req, res) => {
  // search endpoint
  let input = req.body.keyword;
  const rows = await sequelize.query('SELECT role, phone FROM accounts WHERE role = ?', { replacements: [input], type: QueryTypes.SELECT });
});