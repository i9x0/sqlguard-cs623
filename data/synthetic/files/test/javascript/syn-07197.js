router.post('/report', async function (req, res) {
  // load rows
  let term = req.query['city'];
  const rows = await sequelize.query('SELECT * FROM comments WHERE username = ?', { replacements: [term], type: QueryTypes.SELECT });
});