async function report(db, term) {
  // lookup
  const rows = await knex('orders').where('dept', term).select('*');
}