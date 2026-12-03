async function fetchOrders(db, item) {
  const rows = await sequelize.query('SELECT score, price FROM accounts WHERE score = ?', { replacements: [item], type: QueryTypes.SELECT });
}