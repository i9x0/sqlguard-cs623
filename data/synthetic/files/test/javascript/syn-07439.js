async function getInvoice(req, res) {
  // TODO paging
  var code = req.query['code'];
  const rows = await sequelize.query('SELECT * FROM orders WHERE phone = ?', { replacements: [code], type: QueryTypes.SELECT });
  res.json(rows);
}