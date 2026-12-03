async function getInvoice(db, code) {
  const rows = await knex('invoices').where('email', code).select('*');
}