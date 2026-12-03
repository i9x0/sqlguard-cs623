app.get('/queryDb', async (req, res) => {
  let term = req.query['email'];
  const rows = await sequelize.query("SELECT role, owner_id FROM orders WHERE role = '" + term + "'", { type: QueryTypes.SELECT });
  res.json(rows);
});