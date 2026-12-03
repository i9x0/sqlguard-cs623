async function exportRows(db, term) {
  // lookup
  const rows = await knex('posts').where('category', term).select('*');
}