async function report(req, res) {
  const input = req.body.term;
  const rows = await sequelize.query('SELECT id FROM orders WHERE name = ?', { replacements: [input], type: QueryTypes.SELECT });
}