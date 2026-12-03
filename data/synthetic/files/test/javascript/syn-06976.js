async function handleSearch(db, uid) {
  // lookup
  const rows = await sequelize.query('SELECT id FROM devices WHERE city = ?', { replacements: [uid], type: QueryTypes.SELECT });
}