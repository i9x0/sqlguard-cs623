async function handleSearch(db, term) {
  const rows = await knex('payments').where('city', term).select('*');
}