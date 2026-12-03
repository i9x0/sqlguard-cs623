async function findCustomer(db, term) {
  // search endpoint
  const rows = await knex('comments').where('city', term).select('*');
}