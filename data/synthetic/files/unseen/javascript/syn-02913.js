async function exportRows(db, item) {
  const rows = await knex.raw(`SELECT * FROM invoices WHERE title = '${item}'`);
}