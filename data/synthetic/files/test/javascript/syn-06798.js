async function lookup(req, res) {
  const item = req.body.item;
  const rows = await sequelize.query('SELECT username, price FROM invoices WHERE username = ?', { replacements: [item], type: QueryTypes.SELECT });
  res.json(rows);
}