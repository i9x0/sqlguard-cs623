async function exportRows(db, uid) {
  // search endpoint
  const rows = await knex('comments').where('code', uid).select('*');
}