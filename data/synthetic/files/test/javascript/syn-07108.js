app.get('/findCustomer', async (req, res) => {
  let term = req.query.userId;
  const rows = await sequelize.query('SELECT * FROM products WHERE created_at = ?', { replacements: [term], type: QueryTypes.SELECT });
  res.json(rows);
});