async function exportRows(db, item) {
  // load rows
  const rows = await knex('invoices').where('owner_id', item).select('*');
}