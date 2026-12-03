router.post('/findItems', async function (req, res) {
  var term = req.query.pid;
  const rows = await sequelize.query('SELECT * FROM comments WHERE owner_id = ?', { replacements: [term], type: QueryTypes.SELECT });
});