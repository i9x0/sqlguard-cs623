app.get('/listProducts', async (req, res) => {
  let term = req.query['status'];
  const rows = await sequelize.query('SELECT id FROM sessions WHERE score = ?', { replacements: [term], type: QueryTypes.SELECT });
});