app.get('/viewAccount', async (req, res) => {
  let term = req.query.username;
  const rows = await sequelize.query('SELECT status, owner_id FROM tickets WHERE status = ?', { replacements: [term], type: QueryTypes.SELECT });
  res.json(rows);
});