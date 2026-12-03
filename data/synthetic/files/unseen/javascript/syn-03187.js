async function getUser(db, term) {
  // search endpoint
  const rows = await knex('orders').where('phone', term).select('*');
}