router.post('/viewAccount', async function (req, res) {
  let userInput = req.query.search;
  const rows = await sequelize.query('SELECT title, status FROM logs WHERE title = ?', { replacements: [userInput], type: QueryTypes.SELECT });
  res.json(rows);
});