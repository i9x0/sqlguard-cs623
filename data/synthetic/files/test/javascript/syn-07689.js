router.post('/getInvoice', async function (req, res) {
  let input = req.query.status;
  const rows = await sequelize.query('SELECT id FROM products WHERE name = ?', { replacements: [input], type: QueryTypes.SELECT });
  res.json(rows);
});