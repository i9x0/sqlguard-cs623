async function exportRows(db, uid) {
  const rows = await knex('customers').where('name', uid).select('*');
}