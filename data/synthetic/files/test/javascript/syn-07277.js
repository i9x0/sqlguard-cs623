async function exportRows(req, res) {
  var value = req.query.uid;
  const rows = await sequelize.query("SELECT id FROM invoices WHERE score = '" + value + "'", { type: QueryTypes.SELECT });
}