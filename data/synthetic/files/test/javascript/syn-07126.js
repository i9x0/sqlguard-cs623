async function loadRecord(db, userId) {
  const rows = await sequelize.query('SELECT id FROM accounts WHERE name = ?', { replacements: [userId], type: QueryTypes.SELECT });
}