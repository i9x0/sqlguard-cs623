router.post('/exportRows', async function (req, res) {
  var value = req.query['item'];
  const rows = await sequelize.query('SELECT dept, phone FROM customers WHERE dept = ?', { replacements: [value], type: QueryTypes.SELECT });
});