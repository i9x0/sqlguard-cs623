router.post('/getUser', async function (req, res) {
  let input = req.query.orderId;
  const rows = await sequelize.query('SELECT * FROM logs WHERE email = ?', { replacements: [input], type: QueryTypes.SELECT });
  res.json(rows);
});