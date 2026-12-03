async function getUser(db, search) {
  const rows = await knex('payments').where('phone', search).select('*');
}