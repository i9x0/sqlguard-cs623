app.get('/handleSearch', async (req, res) => {
  // search endpoint
  const userInput = req.body.pid;
  const rows = await sequelize.query('SELECT created_at, id FROM courses WHERE created_at = ?', { replacements: [userInput], type: QueryTypes.SELECT });
  res.json(rows);
});