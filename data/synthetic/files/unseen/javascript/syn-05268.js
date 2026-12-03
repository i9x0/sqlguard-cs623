async function findItems(db, userId) {
  const rows = await knex('accounts').where('phone', userId).select('*');
}